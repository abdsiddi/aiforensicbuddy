import os
import argparse

from train import load_model, train_and_save_model
from processing import analyze_video_with_model


if __name__ == "__main__":

    model_file = "rf_cctv_model.pkl"
    csv_file = "cctv_features_labels_chunks.csv"

    if os.path.exists(model_file):
        model = load_model(model_file)
    else:
        model = train_and_save_model(csv_file, model_file, n_trees=100)
        print("Model trained. Re-run with --video <filename>")
        raise SystemExit(0)

    parser = argparse.ArgumentParser(
        description="Analyze CCTV video for tamper detection."
    )

    parser.add_argument("--video", type=str)
    parser.add_argument("--chunk", type=float, default=0.5)
    parser.add_argument("--parallel", action="store_true")
    parser.add_argument(
        "--exreport",
        action="store_true",
        help="Include confidence and second-best label per chunk"
    )

    args = parser.parse_args()

    if not args.video:
        print("Use --video <filename>")
        raise SystemExit(1)

    merged, chunks = analyze_video_with_model(
        args.video,
        model,
        chunk_size_seconds=args.chunk,
        parallel=args.parallel,
        explain=args.exreport
    )

    out = f"{os.path.splitext(args.video)[0]}_tamper_report.txt"

    with open(out, "w") as f:
        f.write(f"Video: {args.video}\n")
        f.write(f"Chunk size: {args.chunk}\n\n")

        f.write("Merged intervals:\n")
        for m in merged:
            f.write(f"{m['start']:.2f}, {m['end']:.2f}, {m['label']}\n")

        f.write("\nDetailed chunks:\n")
        for c in chunks:
            line = (
                f"{c['start']:.2f}, {c['end']:.2f}, "
                f"{c['timestamp']:.2f}, {c['label']}"
            )

            if args.exreport:
                line += (
                    f", conf={c['confidence']}%, "
                    f"second={c['second_label']}"
                )

            f.write(line + "\n")

    print(f"Report written to {out}")
