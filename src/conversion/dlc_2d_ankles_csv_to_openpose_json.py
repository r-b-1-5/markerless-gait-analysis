"""Convert a DeepLabCut 2D ankle CSV export into frame-wise OpenPose-style JSON.

This follows the original 2D-ankle conversion notebook: the ``bodyparts``
column identifies the frame and the first remaining CSV column is omitted
from the output keypoint array, as in the source notebook.
"""
from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path


def convert_dlc_2d_ankles_csv_to_openpose_json(
    csv_file_path: str | Path,
    output_dir: str | Path,
    prefix: str = "dlc",
) -> list[Path]:
    """Write one JSON file for each CSV row, using the ``bodyparts`` frame id.

    Frame names use at least four digits (dlc0000.json, dlc0001.json, ...),
    matching the original notebook's naming convention.
    """
    csv_path = Path(csv_file_path)
    destination = Path(output_dir)
    if not csv_path.is_file():
        raise FileNotFoundError(f"CSV file not found: {csv_path}")
    destination.mkdir(parents=True, exist_ok=True)

    output_paths: list[Path] = []
    with csv_path.open("r", encoding="utf-8", newline="") as csv_file:
        reader = csv.DictReader(csv_file)
        if not reader.fieldnames or "bodyparts" not in reader.fieldnames:
            raise ValueError("CSV must contain a 'bodyparts' column")
        keypoint_fields = reader.fieldnames[1:]
        for row_number, row in enumerate(reader, start=2):
            try:
                frame_index = int(row["bodyparts"])
                keypoints = [float(row[field]) for field in keypoint_fields]
            except (TypeError, ValueError, KeyError) as exc:
                raise ValueError(f"Could not parse CSV row {row_number}") from exc

            payload = {"people": [{"pose_keypoints_2d": keypoints}]}
            output_path = destination / f"{prefix}{frame_index:04d}.json"
            output_path.write_text(json.dumps(payload), encoding="utf-8")
            output_paths.append(output_path)

    return output_paths


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file", help="DeepLabCut 2D ankle CSV file to convert")
    parser.add_argument("--output-dir", required=True, help="Directory for JSON frames")
    parser.add_argument("--prefix", default="dlc", help="Output filename prefix (default: dlc)")
    args = parser.parse_args()
    outputs = convert_dlc_2d_ankles_csv_to_openpose_json(args.csv_file, args.output_dir, args.prefix)
    print(f"Created {len(outputs)} JSON frame(s) in {Path(args.output_dir).resolve()}")


if __name__ == "__main__":
    main()
