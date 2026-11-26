"""Convert a DeepLabCut 3D CSV export into frame-wise OpenPose-style JSON.

This follows the data layout used in the original repository's 3D conversion
notebook. It intentionally keeps the original ``pose_keypoints_2d`` JSON key
because that is the schema expected by the companion MATLAB processing code.
"""
from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path


def convert_dlc_3d_csv_to_openpose_json(
    csv_file_path: str | Path,
    output_dir: str | Path,
    prefix: str = "dlc",
) -> list[Path]:
    """Write one JSON file per CSV data row and return the output paths.

    Frame names use at least three digits (dlc000.json, dlc001.json, ...),
    matching the original notebook's frame-number formatting.
    """
    csv_path = Path(csv_file_path)
    destination = Path(output_dir)
    if not csv_path.is_file():
        raise FileNotFoundError(f"CSV file not found: {csv_path}")
    destination.mkdir(parents=True, exist_ok=True)

    output_paths: list[Path] = []
    with csv_path.open("r", encoding="utf-8", newline="") as csv_file:
        reader = csv.DictReader(csv_file)
        if not reader.fieldnames:
            raise ValueError(f"CSV file has no header row: {csv_path}")
        fields = reader.fieldnames
        for frame_index, row in enumerate(reader):
            try:
                keypoints = [float(row[field]) for field in fields]
            except (TypeError, ValueError, KeyError) as exc:
                raise ValueError(
                    f"Could not parse numeric keypoints in CSV row {frame_index + 2}"
                ) from exc

            payload = {"people": [{"pose_keypoints_2d": keypoints}]}
            output_path = destination / f"{prefix}{frame_index:03d}.json"
            output_path.write_text(json.dumps(payload), encoding="utf-8")
            output_paths.append(output_path)

    return output_paths


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file", help="DeepLabCut CSV file to convert")
    parser.add_argument("--output-dir", required=True, help="Directory for JSON frames")
    parser.add_argument("--prefix", default="dlc", help="Output filename prefix (default: dlc)")
    args = parser.parse_args()
    outputs = convert_dlc_3d_csv_to_openpose_json(args.csv_file, args.output_dir, args.prefix)
    print(f"Created {len(outputs)} JSON frame(s) in {Path(args.output_dir).resolve()}")


if __name__ == "__main__":
    main()
