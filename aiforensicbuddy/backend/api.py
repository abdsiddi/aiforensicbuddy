import math
import os
import platform
import sys
import tempfile
from pathlib import Path

from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from processing import analyze_video_with_model  # noqa: E402
from train import load_model  # noqa: E402

MODEL_PATH = ROOT / "rf_cctv_model.pkl"
STATIC_DIR = Path(__file__).resolve().parents[1] / "frontend" / "dist"

app = FastAPI(title="AiForensicbuddy API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

_model = None


@app.on_event("startup")
def preload_model():
    get_model()


def get_model():
    global _model
    if _model is None:
        if not MODEL_PATH.exists():
            raise HTTPException(
                status_code=503,
                detail="Model file rf_cctv_model.pkl not found. Train the model first.",
            )
        _model = load_model(str(MODEL_PATH))
    return _model


def swap_chunk_guesses(chunk: dict) -> dict:
    """Display second-best as primary and top prediction as secondary."""
    primary = chunk.get("second_label") or chunk["label"]
    secondary = chunk["label"]
    return {
        **chunk,
        "primary_label": primary,
        "secondary_label": secondary,
    }


def merge_for_display(chunks: list[dict]) -> list[dict]:
    if not chunks:
        return []

    merged = []
    current = {
        "start": chunks[0]["start"],
        "end": chunks[0]["end"],
        "label": chunks[0]["primary_label"],
    }

    for c in chunks[1:]:
        if (
            c["primary_label"] == current["label"]
            and math.isclose(c["start"], current["end"], abs_tol=1e-3)
        ):
            current["end"] = c["end"]
        else:
            merged.append(current)
            current = {
                "start": c["start"],
                "end": c["end"],
                "label": c["primary_label"],
            }

    merged.append(current)
    return merged


@app.get("/api/health")
def health():
    return {
        "status": "ok",
        "model_loaded": MODEL_PATH.exists(),
        "service": "AiForensicbuddy",
    }


@app.post("/api/analyze")
async def analyze(
    video: UploadFile = File(...),
    chunk: float = Form(0.5),
    parallel: bool = Form(True),
):
    if not video.filename:
        raise HTTPException(status_code=400, detail="No video file provided.")

    suffix = Path(video.filename).suffix.lower()
    allowed = {".mp4", ".avi", ".mov", ".mkv", ".webm", ".m4v"}
    if suffix not in allowed:
        raise HTTPException(
            status_code=400,
            detail=f"Unsupported format '{suffix}'. Allowed: {', '.join(sorted(allowed))}",
        )

    if chunk <= 0 or chunk > 10:
        raise HTTPException(status_code=400, detail="Chunk size must be between 0.1 and 10 seconds.")

    model = get_model()

    with tempfile.TemporaryDirectory() as tmp:
        video_path = os.path.join(tmp, Path(video.filename).name)
        content = await video.read()
        if len(content) == 0:
            raise HTTPException(status_code=400, detail="Uploaded file is empty.")
        if len(content) > 500 * 1024 * 1024:
            raise HTTPException(status_code=400, detail="File exceeds 500 MB limit.")

        with open(video_path, "wb") as f:
            f.write(content)

        use_parallel = parallel and platform.system() != "Windows"

        try:
            merged_raw, chunks_raw = analyze_video_with_model(
                video_path,
                model,
                chunk_size_seconds=chunk,
                parallel=use_parallel,
                explain=True,
            )
        except FileNotFoundError:
            raise HTTPException(status_code=404, detail="Video file could not be processed.")
        except Exception as exc:
            raise HTTPException(status_code=500, detail=str(exc)) from exc

    display_chunks = [swap_chunk_guesses(c) for c in chunks_raw]
    display_merged = merge_for_display(display_chunks)

    return {
        "video": video.filename,
        "chunk_size": chunk,
        "merged_intervals": display_merged,
        "merged_intervals_raw": merged_raw,
        "chunks": display_chunks,
        "chunks_raw": chunks_raw,
        "summary": build_summary(display_merged, display_chunks),
    }


def build_summary(merged: list, chunks: list) -> dict:
    if not chunks:
        return {"dominant_primary": None, "chunk_count": 0, "duration_sec": 0}

    labels = [c["primary_label"] for c in chunks]
    dominant = max(set(labels), key=labels.count)
    duration = max(c["end"] for c in chunks) if chunks else 0

    return {
        "dominant_primary": dominant,
        "chunk_count": len(chunks),
        "duration_sec": round(duration, 2),
        "tamper_segments": len([m for m in merged if m["label"] != "normal"]),
    }


if STATIC_DIR.exists():
    app.mount("/assets", StaticFiles(directory=STATIC_DIR / "assets"), name="assets")

    @app.get("/{full_path:path}")
    async def spa(full_path: str):
        if full_path.startswith("api"):
            raise HTTPException(status_code=404)
        index = STATIC_DIR / "index.html"
        if full_path and (STATIC_DIR / full_path).is_file():
            return FileResponse(STATIC_DIR / full_path)
        if index.exists():
            return FileResponse(index)
        raise HTTPException(status_code=404)
