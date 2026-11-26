# Original-to-restructured file map

The reorganization changes paths and documentation, not the tracking or
MATLAB gait-analysis algorithms.

| Original location | New location |
|---|---|
| `Deeplabcut 2D Default model/` | `src/deeplabcut/2d/pretrained_model/` |
| `Deeplabcut 2D Train Model on Labelled Frames/` | `src/deeplabcut/2d/train_custom_model/` |
| `Deeplabcut Downsampling the videos before training/` | `src/deeplabcut/2d/preprocessing/` |
| `Deeplabcut 3D/` | `src/deeplabcut/3d/` |
| `Openpose 2D analysis script/` | `src/openpose/2d/` |
| CSV-to-JSON conversion notebooks | `src/conversion/notebooks/` |
| CSV-to-JSON source logic | `src/conversion/*.py` (standalone Python entry points added; original notebooks retained) |
| `Step Lengths and Other Metrics/Openpose 2D/` | `src/gait_analysis/matlab/openpose_2d_body25/` |
| `Step Lengths and Other Metrics/Deeplabcut 2D Only Ankles/` | `src/gait_analysis/matlab/deeplabcut_2d_ankles/` |
| `Step Lengths and Other Metrics/Deeplabcut or Anipose 2D 4 Keypoints.../` | `src/gait_analysis/matlab/deeplabcut_anipose_2d_4_keypoints/` |
| `Step Lengths and Other Metrics/Deeplabcut or Anipose 2D 5 Keypoints.../` | `src/gait_analysis/matlab/deeplabcut_anipose_2d_5_keypoints/` |
| `Step Lengths and Other Metrics/3D coordinates/` | `src/gait_analysis/matlab/deeplabcut_3d_coordinates/` |
| Included CSV, MP4, JSON and MAT examples | `content/sample_data/` |

Every original `.ipynb`, `.md`, `.m`, `.csv`, `.mp4`, `.MP4`, `.mat`, and
`.json` payload has been retained in an appropriate new location. The new
Python converter scripts are additive; they do not replace the notebooks.
