# Markerless-Gait-Analysis

**A collection of video-based 2D/3D pose-tracking and gait-analysis workflows using DeepLabCut, OpenPose, Python, and MATLAB.**

Markerless-Tracking brings together workflows for estimating body landmarks from video, preparing tracking outputs, converting pose data into frame-wise JSON, and calculating gait-related measurements. It includes pretrained and custom DeepLabCut workflows, two-camera DeepLabCut 3D guidance, an OpenPose video-analysis notebook, Python CSV-to-JSON converters, and MATLAB gait-analysis variants.

> **Project scope:** This repository is a collection of research workflows, notebooks, and scripts—not a single installable Python package or a one-command end-to-end application. The tracking, conversion, and gait-analysis stages use different tools and have separate environment requirements.

## Highlights

- **2D pose estimation:** use a pretrained DeepLabCut model or train a custom model from manually labelled frames.
- **3D pose estimation:** follow the two-camera DeepLabCut calibration, triangulation, and visualization workflow.
- **OpenPose inference:** run the retained notebook to detect poses in video and write frame-wise JSON outputs.
- **Video preparation:** downsample videos before downstream DeepLabCut workflows.
- **Pose-data conversion:** convert DeepLabCut 2D ankle or 3D coordinate CSV files into the frame-wise JSON structure used by the MATLAB processing scripts.
- **Gait analysis:** choose from five MATLAB variants for OpenPose BODY_25, DeepLabCut ankle-only, 2D four-/five-keypoint, or 3D coordinate data.
- **Cloud workflow:** run the Python conversion scripts and compatible tracking workloads in Kaggle; run the interactive MATLAB stage in MATLAB.

## Contents

- [Workflow overview](#workflow-overview)
- [Repository structure](#repository-structure)
- [Quick start: run a Python converter](#quick-start-run-a-python-converter)
- [Requirements and environments](#requirements-and-environments)
- [DeepLabCut 2D](#deeplabcut-2d)
- [Video downsampling](#video-downsampling)
- [DeepLabCut 3D](#deeplabcut-3d)
- [OpenPose 2D](#openpose-2d)
- [Convert DeepLabCut CSV files to JSON](#convert-deeplabcut-csv-files-to-json)
- [MATLAB gait analysis](#matlab-gait-analysis)
- [Input and output formats](#input-and-output-formats)
- [Known limitations and troubleshooting](#known-limitations-and-troubleshooting)
- [References and acknowledgements](#references-and-acknowledgements)
- [Contributing and support](#contributing-and-support)

## Workflow overview

The repository supports several routes through a video-based analysis pipeline. You do not need to run every stage: choose the pose-estimation method and gait-analysis variant that match your data.

![Markerless-Tracking Pipeline](assets/flowchart.svg)

The diagram is a guide to the available stages, not an automatic pipeline. In particular, DeepLabCut model setup/training, OpenPose compilation, camera calibration, and the MATLAB review steps require their own preparation.

## Repository structure

```text
Markerless-Tracking/
├── content/
│   ├── environments/             # Environment and dependency notes
│   └── sample_data/               # Example CSV, JSON, videos, and MAT files
├── src/
│   ├── conversion/
│   │   ├── notebooks/             # Original CSV-to-JSON notebooks
│   │   ├── dlc_2d_ankles_csv_to_openpose_json.py
│   │   └── dlc_3d_csv_to_openpose_json.py
│   ├── deeplabcut/
│   │   ├── 2d/
│   │   │   ├── pretrained_model/
│   │   │   ├── train_custom_model/
│   │   │   └── preprocessing/
│   │   └── 3d/
│   ├── openpose/2d/               # OpenPose video-analysis notebook
│   └── gait_analysis/
│       └── matlab/                # Five MATLAB gait-analysis variants
├── MIGRATION_MAP.md               # Original-to-restructured path mapping
└── README.md
```

The original notebooks and MATLAB algorithms are retained. The reorganization and new Python converter entry points are described in [`MIGRATION_MAP.md`](MIGRATION_MAP.md). Additional workflow notes are available in:

- [`content/README.md`](content/README.md) — sample-data notes.
- [`content/environments/README.md`](content/environments/README.md) — environment separation and dependency guidance.
- [`src/deeplabcut/3d/README.md`](src/deeplabcut/3d/README.md) — two-camera DeepLabCut 3D procedure.
- [`src/gait_analysis/README.md`](src/gait_analysis/README.md) — MATLAB variants and how to launch them.

## Quick start: run a Python converter

The two CSV-to-JSON scripts are the simplest entry points in this repository. They use only the Python standard library, so no third-party Python packages are required for these conversions.

### 1. Get the repository

```bash
git clone https://github.com/r-b-1-5/Markerless-Tracking.git
cd Markerless-Tracking
```

If you have downloaded the restructured ZIP instead, extract it and change into the extracted `Markerless-Tracking-restructured` directory.

### 2. Check Python

Python **3.10 or newer** is required for the standalone converter scripts.

```bash
python --version
```

### 3. Convert the included 3D example CSV

```bash
python src/conversion/dlc_3d_csv_to_openpose_json.py \
  content/sample_data/dlc_3d_csv_to_openpose_json/temp1.csv \
  --output-dir outputs/dlc_3d_json
```

The example CSV contains 300 frame rows. The command writes one JSON file per row to `outputs/dlc_3d_json/`, starting with `dlc000.json`.

### 4. Convert your own CSV

Replace the sample path with the path to your DeepLabCut CSV export:

```bash
python src/conversion/dlc_3d_csv_to_openpose_json.py \
  /path/to/your_dlc_3d_export.csv \
  --output-dir /path/to/output_json
```

For the 2D ankle converter, use:

```bash
python src/conversion/dlc_2d_ankles_csv_to_openpose_json.py \
  /path/to/your_dlc_2d_ankles_export.csv \
  --output-dir /path/to/output_json
```

The required CSV columns and JSON conventions are described in [Input and output formats](#input-and-output-formats). Some DeepLabCut exports contain multiple header rows; prepare these as a single header row with unique column names and numeric data rows before using the converters. The original conversion notebooks retain comments describing this preparation step.

## Requirements and environments

There is intentionally **no single root `requirements.txt`**. The workflows do not share one dependency stack, and combining them can create version conflicts.

| Workflow | Main requirements | Notes |
|---|---|---|
| CSV-to-JSON conversion | Python 3.10+ | Python standard library only; no `pip install` required. |
| DeepLabCut 2D/3D | A DeepLabCut-compatible Python environment; compatible PyTorch/CUDA or other supported backend as required by the chosen release | The currently published installation guide lists Python 3.10–3.12; verify the supported range for the release you install. A GPU is recommended for inference/training. |
| OpenPose 2D | OpenPose executable, model weights, and compatible native build/runtime dependencies | The retained notebook builds the C++/Caffe application; this is not a normal `pip`-only install. |
| MATLAB gait analysis | MATLAB and the functions/toolboxes required by the selected variant | The scripts use interactive dialogs, video I/O, plots, and signal-processing functions. |

Useful setup references:

- [DeepLabCut installation guide](https://deeplabcut.github.io/DeepLabCut/docs/installation.html)
- [DeepLabCut documentation](https://deeplabcut.github.io/DeepLabCut/)
- [OpenPose repository and installation notes](https://github.com/CMU-Perceptual-Computing-Lab/openpose)
- [Kaggle Notebooks documentation](https://www.kaggle.com/docs/notebooks)

The original notebooks include Google Colab paths and historical setup cells, including `%tensorflow_version 1.x`. Treat those cells as part of the original workflow record, not as guaranteed instructions for a current local, Colab, or Kaggle environment. See [`content/environments/README.md`](content/environments/README.md).

## DeepLabCut 2D

Two 2D routes are retained.

### Pretrained model

Notebook: [`pretrained_model_evaluation.ipynb`](src/deeplabcut/2d/pretrained_model/pretrained_model_evaluation.ipynb)

This notebook demonstrates creating a DeepLabCut project with a pretrained Model Zoo model, analysing a video, and generating trajectory/labeled-video outputs. It includes a historical Google Colab setup. Before running it outside that original environment, update the video paths, file-transfer cells, and package/API setup for your installed DeepLabCut version.

For a current DeepLabCut installation and API, refer to the [official documentation](https://deeplabcut.github.io/DeepLabCut/).

### Custom model

The custom-training workflow is documented in this order:

1. [`step_0_installing_deeplabcut.md`](src/deeplabcut/2d/train_custom_model/step_0_installing_deeplabcut.md) — original local installation notes.
2. [`step_1_create_project_and_label_videos.md`](src/deeplabcut/2d/train_custom_model/step_1_create_project_and_label_videos.md) — create a project, extract frames, and label them.
3. [`train_labelled_videos.ipynb`](src/deeplabcut/2d/train_custom_model/train_labelled_videos.ipynb) — create a training dataset, train/evaluate the network, and analyse videos.

The notebook expects a DeepLabCut project that has already been created and labelled, including its `config.yaml` and labelled-frame data. The original notebook uses Colab-specific Drive mounting and paths. For a cloud GPU workflow, prepare and label the project in a compatible desktop environment, then copy the complete project to writable cloud storage before training.

The training sequence is: create the training dataset, train the network, evaluate it, analyse videos, and optionally filter predictions/create labeled videos. A representative API sequence is shown below; function arguments can vary between DeepLabCut releases, so check the installed version's API before running it:

```python
import deeplabcut

config_path = "/path/to/project/config.yaml"
videos = ["/path/to/video.mp4"]

deeplabcut.create_training_dataset(config_path)
deeplabcut.train_network(config_path, shuffle=1)
deeplabcut.evaluate_network(config_path, Shuffles=[1], plotting=True)
deeplabcut.analyze_videos(config_path, videos, save_as_csv=True)
```

## Video downsampling

The original DeepLabCut downsampling notes are in [`video_downsampling.md`](src/deeplabcut/2d/preprocessing/video_downsampling.md).

The example uses `deeplabcut.DownSampleVideo` to create a smaller video before frame extraction/training. The dimensions should be selected for the orientation and resolution of your source video:

```python
import deeplabcut

deeplabcut.DownSampleVideo(
    "path/to/input_video.mp4",
    width=360,
    height=640,
    outsuffix="cropped",
)
```

Check the installed DeepLabCut version and `help(deeplabcut.DownSampleVideo)` for the available parameters. Confirm the output dimensions and update the video paths in the project configuration before continuing.

## DeepLabCut 3D

The retained 3D guidance targets a **two-camera** workflow. It covers project creation, camera calibration, undistortion, 2D pose analysis, triangulation, and 3D labeled-video generation.

Read [`src/deeplabcut/3d/README.md`](src/deeplabcut/3d/README.md) before starting. In particular:

- Record synchronized videos from both cameras.
- Collect paired checkerboard calibration images and keep camera naming consistent.
- Configure the 2D project paths, body-part names, snapshots, and 3D skeleton consistently.
- Inspect calibration/undistortion results before triangulating.
- Keep the paired videos and triangulated outputs organized together.

DeepLabCut's 3D APIs and configuration fields are version-sensitive. Use the repository notes together with the documentation for the DeepLabCut version installed in your environment.

## OpenPose 2D

Notebook: [`openpose_video_analysis.ipynb`](src/openpose/2d/openpose_video_analysis.ipynb)

The notebook demonstrates building the [CMU OpenPose](https://github.com/CMU-Perceptual-Computing-Lab/openpose) project, running pose estimation on a sample/custom video, writing frame JSON files, and converting the labeled AVI output to MP4 with `ffmpeg`.

The core command in the notebook has this form:

```bash
./build/examples/openpose/openpose.bin \
  --video /path/to/input_video.mp4 \
  --write_json /path/to/output_json/ \
  --display 0 \
  --write_video /path/to/labeled_video.avi
```

OpenPose must be compiled or installed as a compatible native application, and its model weights must be available. The notebook's build instructions use a historical CUDA/Caffe/CMake toolchain; do not assume that those pinned commands will build successfully on a newer machine or Kaggle image. Consult the [official OpenPose installation requirements](https://github.com/CMU-Perceptual-Computing-Lab/openpose/tree/master/doc/installation).

## Convert DeepLabCut CSV files to JSON

The two standalone converters are in `src/conversion/`. Original notebook versions are retained in `src/conversion/notebooks/`.

### 3D coordinate CSV

Script: [`dlc_3d_csv_to_openpose_json.py`](src/conversion/dlc_3d_csv_to_openpose_json.py)

- Expects a header row followed by rows of numeric coordinate values.
- Converts every CSV data row into one JSON file.
- Preserves the input column order in the output keypoint array.
- Names files sequentially: `dlc000.json`, `dlc001.json`, and so on.

### 2D ankle CSV

Script: [`dlc_2d_ankles_csv_to_openpose_json.py`](src/conversion/dlc_2d_ankles_csv_to_openpose_json.py)

- Requires a column named `bodyparts`; its integer value is used as the frame number in the output filename.
- Writes numeric values from CSV columns after the first column into the keypoint array, preserving their column order.
- Uses at least four digits in the output frame name, e.g. `dlc0000.json`.

Both converters accept an optional `--prefix` argument. For example:

```bash
python src/conversion/dlc_3d_csv_to_openpose_json.py \
  input.csv --output-dir outputs/json --prefix frame_
```

The scripts can also be imported from Python by adding `src/conversion` to `sys.path`:

```python
import sys
from pathlib import Path

sys.path.insert(0, str(Path("src/conversion").resolve()))
from dlc_3d_csv_to_openpose_json import convert_dlc_3d_csv_to_openpose_json

written_files = convert_dlc_3d_csv_to_openpose_json(
    "content/sample_data/dlc_3d_csv_to_openpose_json/temp1.csv",
    "outputs/dlc_3d_json",
)
print(f"Created {len(written_files)} JSON files")
```

## MATLAB gait analysis

The final gait-analysis stage is implemented in MATLAB, not Python. Five variants are provided under [`src/gait_analysis/matlab/`](src/gait_analysis/matlab/), with a summary in [`src/gait_analysis/README.md`](src/gait_analysis/README.md).

| Variant folder | Intended pose data |
|---|---|
| `openpose_2d_body25/` | OpenPose 2D BODY_25 landmarks |
| `deeplabcut_2d_ankles/` | DeepLabCut 2D ankle-only data |
| `deeplabcut_anipose_2d_4_keypoints/` | 2D ankle and knee keypoints |
| `deeplabcut_anipose_2d_5_keypoints/` | 2D ankle, knee, and hip keypoints |
| `deeplabcut_3d_coordinates/` | DeepLabCut 3D coordinates |

### Run a variant

1. Open MATLAB.
2. Set MATLAB's **Current Folder** to the selected variant directory.
3. Make the required frame-wise JSON files, original video, and labeled video available to the file-selection dialogs.
4. Run the main function in the MATLAB Command Window:

```matlab
OpenPoseGaitAnalysis_JS
```

The workflow calls the variant's processing, leg-identification correction, gap-filling/filtering, gait-event detection, and gait-parameter calculation functions. The 2D variants also call the scaling step; the 3D variant skips it because the source workflow assumes scale was established during checkerboard calibration.

The scripts use interactive MATLAB dialogs and figures, along with video and signal-processing functions (including `VideoReader`, `findpeaks`, `butter`, and `filtfilt`). Check that the corresponding MATLAB functionality/toolboxes are available in your installation. Review and correct leg identification and gait events, and verify the scale and input frame sequence before using the calculated measurements. These `.m` files have been retained as MATLAB code; they have not been ported to Python.

## Input and output formats

| Stage | Typical inputs | Typical outputs |
|---|---|---|
| DeepLabCut 2D | Video, project `config.yaml`, model snapshot | Pose predictions (CSV/HDF5), trajectories, labeled video |
| DeepLabCut 3D | Synchronized two-camera videos, camera calibration, 2D project/configuration | Triangulated 3D pose files and optional 3D labeled video |
| OpenPose 2D | Video, OpenPose executable and model weights | Frame-wise JSON and labeled video |
| CSV-to-JSON conversion | DeepLabCut CSV export | One JSON file per frame/row |
| MATLAB gait analysis | Frame-wise JSON, videos, and (for 2D) a scale distance | MATLAB `.mat` results and gait-parameter calculations |

### JSON structure used by the MATLAB workflow

The converters write a compact OpenPose-style JSON payload:

```json
{
  "people": [
    {
      "pose_keypoints_2d": [0.0, 1.0, 2.0]
    }
  ]
}
```

The array is populated from the selected CSV columns in their original order. **Compatibility note:** the 3D converter also writes 3D coordinate values under the legacy key `pose_keypoints_2d`. This field name is retained because it is the key expected by the accompanying MATLAB processing code; it does not mean those 3D values are 2D image coordinates. Do not rename or reorder the CSV columns without checking the relevant MATLAB variant.

## Known limitations and troubleshooting

| Situation | What to check |
|---|---|
| `google.colab` import fails | The original DeepLabCut notebooks contain Colab-specific Drive/file-transfer cells. Replace those paths and cells for your environment. |
| `%tensorflow_version 1.x` is not recognized | This is a Colab-specific historical notebook magic. Use a DeepLabCut version and backend supported by your current environment. |
| DeepLabCut cannot write to a Kaggle input path | Copy the project to `/kaggle/working/` and update `config.yaml` paths. |
| GPU is not detected | Check Kaggle's Accelerator setting and the installed PyTorch/CUDA compatibility. |
| OpenPose compilation fails | Check the native compiler, CMake, Caffe, CUDA/cuDNN, and OpenCV versions against the OpenPose build requirements. |
| JSON import fails in MATLAB | Check JSON filename ordering, frame count, numeric keypoint order, and the selected MATLAB variant. |
| Gait analysis opens the wrong data or produces unexpected measurements | Confirm the variant, video/JSON pairing, frame order, leg identities, and scaling distance; review the interactive gait-event plots. |
| You cannot run the MATLAB stage in Kaggle | This stage uses MATLAB `.m` files and GUI interactions; use a MATLAB environment. |
| You are looking for an automated test suite | No repository-wide automated test suite is currently included. Smoke-test the conversion scripts with the included sample CSV, then validate model outputs and gait events with your own representative data. |

The sample assets are examples, not a complete experimental dataset. In particular, your own work may also require trained model weights, a complete DeepLabCut project, synchronized camera videos, calibration images, and all frames for the video being analysed.

## References and acknowledgements

The original project source is [r-b-1-5/Markerless-Tracking](https://github.com/r-b-1-5/Markerless-Tracking). This repository uses or documents the following external tools. Please consult and cite their original publications/documentation when appropriate for your work:

- [DeepLabCut](https://github.com/DeepLabCut/DeepLabCut) — markerless pose estimation and 2D/3D workflows.
- [OpenPose](https://github.com/CMU-Perceptual-Computing-Lab/openpose) — multi-person 2D pose estimation and frame-wise JSON output.
- [Anipose](https://github.com/lambdaloop/anipose) — referenced in the names of selected 2D keypoint workflow variants.
- [MATLAB](https://www.mathworks.com/products/matlab.html) — interactive gait-analysis implementation.

The reorganized folder layout and original-to-new file mapping are documented in [`MIGRATION_MAP.md`](MIGRATION_MAP.md). The original notebooks and MATLAB source files are retained in this repository; see that mapping for their previous locations.

## Contributing and support

If you find a problem, please provide:

- the workflow and file/variant you were using;
- your operating system or cloud platform (for example, Kaggle);
- Python, DeepLabCut, OpenPose, MATLAB, CUDA, and GPU versions where relevant;
- the exact command/cell and the complete error message; and
- a minimal example input when it can be shared safely.

For contributions, keep changes scoped to the relevant workflow and preserve the existing input/output conventions unless a deliberate compatibility change is documented. If this repository is published on GitHub, use its Issues and Pull Requests to discuss and submit changes.
