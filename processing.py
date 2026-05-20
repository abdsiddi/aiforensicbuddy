import cv2
import numpy as np
import os
import math
from multiprocessing import Pool, cpu_count
from functools import partial

from features import extract_features_frame

# ----------------------------
# Process one chunk
# ----------------------------
def process_chunk(video_path, start_frame, frames_per_chunk, fps):

    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        raise RuntimeError(f"Cannot open video {video_path}")

    cap.set(cv2.CAP_PROP_POS_FRAMES, start_frame)
    frames_read = 0
    features = []
    prev_gray = None

    while frames_read < frames_per_chunk:
        ret, frame = cap.read()
        if not ret:
            break

        f = extract_features_frame(frame, prev_gray)
        features.append(f)

        prev_gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        frames_read += 1

    cap.release()

    if not features:
        return None

    agg = np.mean(features, axis=0).tolist()

    chunk_mid_frame = start_frame + len(features) // 2
    timestamp_sec = chunk_mid_frame / fps
    start_time = start_frame / fps
    end_time = (start_frame + len(features) - 1) / fps

    return (agg, timestamp_sec, start_time, end_time)


# ----------------------------
# Merge adjacent chunks
# ----------------------------
def merge_predictions(chunks_info):

    if not chunks_info:
        return []

    merged = []
    current = chunks_info[0].copy()

    for c in chunks_info[1:]:
        if (
            c["label"] == current["label"] and
            math.isclose(c["start"], current["end"], abs_tol=1e-3)
        ):
            current["end"] = c["end"]
        else:
            merged.append(current)
            current = c.copy()

    merged.append(current)
    return merged


# ----------------------------
# Analyze video
# ----------------------------
def analyze_video_with_model(
    video_path,
    model,
    chunk_size_seconds=0.5,
    parallel=True,
    explain=False
):

    if not os.path.exists(video_path):
        raise FileNotFoundError(video_path)

    cap = cv2.VideoCapture(video_path)
    fps = cap.get(cv2.CAP_PROP_FPS)
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    cap.release()

    frames_per_chunk = max(1, int(round(fps * chunk_size_seconds)))
    start_frames = list(range(0, total_frames, frames_per_chunk))

    worker = partial(
        process_chunk,
        video_path,
        frames_per_chunk=frames_per_chunk,
        fps=fps
    )

    results = []

    if parallel:
        with Pool(min(cpu_count(), len(start_frames))) as p:
            for r in p.imap_unordered(worker, start_frames):
                if r:
                    results.append(r)
    else:
        for sf in start_frames:
            r = worker(sf)
            if r:
                results.append(r)

    results.sort(key=lambda x: x[2])

    X = np.array([r[0] for r in results]).astype(float)

    if explain:
        preds = model.predict_with_votes(X)
    else:
        labels = model.predict(X)
        preds = [{"label": l} for l in labels]

    chunks = []
    for r, p in zip(results, preds):
        _, mid, start, end = r
        entry = {
            "start": start,
            "end": end,
            "timestamp": mid,
            "label": p["label"]
        }

        if explain:
            entry["confidence"] = p["confidence"]
            entry["second_label"] = p["second_label"]

        chunks.append(entry)

    merged = merge_predictions(chunks)
    return merged, chunks
