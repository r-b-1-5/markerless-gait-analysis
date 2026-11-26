# Markerless Tracking

A collection of markerless pose-estimation and gait-analysis workflows using
**DeepLabCut**, **OpenPose**, Python/Jupyter notebooks, CSV-to-JSON conversion,
and MATLAB gait-analysis scripts.

This repository is organized in a reusable research-project layout inspired
by projects such as [PanEcho](https://github.com/CarDS-Yale/PanEcho): runnable
source workflows are under `src/`, example assets and environment notes are
under `content/`, and this README describes setup, inputs, outputs, and
execution. The original algorithms and MATLAB variants are preserved.

> **Important:** this repository is a mixed-language workflow, not a single
> Python package. DeepLabCut/OpenPose notebooks and CSV-to-JSON conversion
> are Python-based. The final gait-event, filtering, scaling, and gait-metric
> workflow is implemented in MATLAB `.m` files.

## Contents

- [Capabilities](#capabilities)
- [Repository structure](#repository-structure)
- [Requirements](#requirements)
- [Run the Python conversion scripts](#run-the-python-conversion-scripts)
- [Run DeepLabCut](#run-deeplabcut)
- [Run OpenPose](#run-openpose)
- [Run 3D DeepLabCut](#run-3d-deeplabcut)
- [Run the MATLAB gait-analysis stage](#run-the-matlab-gait-analysis-stage)
- [Run on Kaggle](#run-on-kaggle)
- [Inputs and outputs](#inputs-and-outputs)
- [Troubleshooting and limitations](#troubleshooting-and-limitations)

## Capabilities

| Workflow | What it does | Main entry point |
|---|---|---|
| DeepLabCut 2D pretrained model | Creates a pretrained DLC project, analyses videos, and creates labeled-video/trajectory outputs | `src/deeplabcut/2d/pretrained_model/pretrained_model_evaluation.ipynb` |
| DeepLabCut 2D custom training | Creates/labels a project, builds a training dataset, trains/evaluates a model, and analyses videos | `src/deeplabcut/2d/train_custom_model/` |
| Video downsampling | Uses `deeplabcut.DownSampleVideo` before downstream training/inference | `src/deeplabcut/2d/preprocessing/video_downsampling.md` |
| DeepLabCut 3D | Two-camera calibration, undistortion, triangulation, and 3D labeled-video generation | `src/deeplabcut/3d/README.md` |
| OpenPose 2D | Builds/runs the OpenPose demo on YouTube or custom videos and writes frame JSON | `src/openpose/2d/openpose_video_analysis.ipynb` |
| DLC CSV to OpenPose-style JSON (2D ankles) | Converts one row per frame to JSON using the original `bodyparts` frame IDs | `src/conversion/dlc_2d_ankles_csv_to_openpose_json.py` |
| DLC CSV to OpenPose-style JSON (3D) | Converts one row per frame to JSON using sequential three-digit frame names | `src/conversion/dlc_3d_csv_to_openpose_json.py` |
| Gait analysis | Manual leg-ID correction, gap filling/filtering, gait event review, scaling (2D), and gait parameter calculations | MATLAB variants under `src/gait_analysis/matlab/` |

## Repository structure

```text
Markerless-Tracking/
├── content/
│   ├── environments/
│   └── sample_data/
│       ├── dlc_3d_csv_to_openpose_json/
│       └── gait_analysis/
├── src/
│   ├── conversion/
│   │   ├── notebooks/
│   │   ├── dlc_2d_ankles_csv_to_openpose_json.py
│   │   └── dlc_3d_csv_to_openpose_json.py
│   ├── deeplabcut/
│   │   ├── 2d/
│   │   └── 3d/
│   ├── openpose/2d/
│   └── gait_analysis/matlab/
├── MIGRATION_MAP.md
└── README.md
```

A more detailed original-to-new path mapping is available in
[`MIGRATION_MAP.md`](MIGRATION_MAP.md). MATLAB variant descriptions are in
[`src/gait_analysis/README.md`](src/gait_analysis/README.md).

## Requirements

- Python 3.10–3.12 is supported by the current DeepLabCut installation guide;
  exact Python/PyTorch/CUDA compatibility depends on the runtime. See the
  [official DeepLabCut installation instructions](https://deeplabcut.github.io/DeepLabCut/docs/installation.html).
- A GPU is recommended for DeepLabCut model training and video inference.
- OpenPose is a native C++/Caffe/CUDA project that must be compiled or
  installed as a compatible binary; it is not installed by `pip install openpose`.
  See the [official OpenPose repository and build requirements](https://github.com/CMU-Perceptual-Computing-Lab/openpose).
- MATLAB is required for the included `.m` gait-analysis applications. These
  scripts use interactive dialogs/plots, video I/O, and signal-processing
  functions. The exact toolbox needs depend on the selected variant.
- The two CSV-to-JSON conversion scripts use only the Python standard library;
  no `pip install` is needed for those scripts.

There is deliberately no single root `requirements.txt`: installing every
workflow into one environment would mix separate and potentially conflicting
DeepLabCut, OpenPose/CUDA, and MATLAB dependencies. Environment notes are in
[`content/environments/README.md`](content/environments/README.md).

## Run the Python conversion scripts

These are the simplest workflows to run with standard Python. From the
repository root:

### Convert DeepLabCut 3D CSV to JSON

```bash
python src/conversion/dlc_3d_csv_to_openpose_json.py \
  content/sample_data/dlc_3d_csv_to_openpose_json/temp1.csv \
  --output-dir outputs/dlc_3d_json
```

The script creates files such as `dlc000.json`, `dlc001.json`, and so on.
Each output uses the JSON shape `people[0].pose_keypoints_2d`, matching the
original converter notebook and the sample JSON files.

### Convert DeepLabCut 2D ankle CSV to JSON

```bash
python src/conversion/dlc_2d_ankles_csv_to_openpose_json.py \
  path/to/deeplabcut_2d_ankles.csv \
  --output-dir outputs/dlc_2d_json
```

The 2D input CSV must contain a `bodyparts` column with integer frame IDs.
The script retains the original notebook's rule of taking numeric values
from the remaining columns after the first CSV field, and writes at least
four-digit frame names (`dlc0000.json`, ...).

The same functions can be imported from a Python script or notebook by
adding `src/conversion/` to `sys.path`:

```python
import sys
from pathlib import Path

sys.path.insert(0, str(Path.cwd() / "src" / "conversion"))
from dlc_3d_csv_to_openpose_json import convert_dlc_3d_csv_to_openpose_json

json_files = convert_dlc_3d_csv_to_openpose_json(
    "content/sample_data/dlc_3d_csv_to_openpose_json/temp1.csv",
    "outputs/dlc_3d_json",
)
print(f"Wrote {len(json_files)} files")
```

## Run DeepLabCut

The original notebooks are retained under `src/deeplabcut/`. They document
two different workflows: a pretrained 2D model and training a custom model
from labelled frames.

### Install DeepLabCut

Use a dedicated environment when working locally. The current official
installation guide recommends a supported Python environment and a
compatible PyTorch/CUDA stack. A simple headless starting point is:

```bash
conda create -n markerless-dlc python=3.12 -y
conda activate markerless-dlc
pip install torch torchvision
pip install deeplabcut
python -c "import deeplabcut; print(deeplabcut.__version__)"
```

Select the PyTorch wheel appropriate for your GPU/CUDA from
[PyTorch Get Started](https://pytorch.org/get-started/locally/) before
installing DeepLabCut. For GUI labeling, install the GUI extra as described
in the official guide. The included historical install notes were written
for an earlier DeepLabCut release and should not override the current guide.

### Pretrained 2D inference (current DeepLabCut API example)

```python
from pathlib import Path
import deeplabcut

video = Path("/path/to/input_video.mp4").resolve()
work_dir = Path("./dlc_results").resolve()

config_path = deeplabcut.create_pretrained_project(
    "MarkerlessDemo",
    "Researcher",
    [str(video)],
    model="full_human",
    working_directory=str(work_dir),
    copy_videos=True,
)
```

The current `create_pretrained_project` function creates a project and can
analyze videos / generate labeled videos based on its parameters. For
separate steps, use the standard DLC API, for example:

```python
deeplabcut.analyze_videos(config_path, [str(video)])
deeplabcut.create_labeled_video(config_path, [str(video)])
deeplabcut.plot_trajectories(config_path, [str(video)])
```

Model names and arguments depend on the DeepLabCut version and engine.
Consult the [ModelZoo API documentation](https://deeplabcut.github.io/DeepLabCut/dev/main/reference/deeplabcut/create_project/modelzoo/).

### Custom model training

The source workflow is documented in:

1. `step_0_installing_deeplabcut.md`
2. `step_1_create_project_and_label_videos.md`
3. `train_labelled_videos.ipynb`

The training notebook expects an existing DeepLabCut project directory and
its `config.yaml`, created after videos are downsampled and frames labelled.
In a current DeepLabCut environment, the high-level API follows this pattern:

```python
import deeplabcut

config_path = "/path/to/project/config.yaml"
videos = ["/path/to/video.mp4"]

deeplabcut.create_training_dataset(config_path)
deeplabcut.train_network(config_path, shuffle=1)
deeplabcut.evaluate_network(config_path, Shuffles=[1], plotting=True)
deeplabcut.analyze_videos(config_path, videos, save_as_csv=True)
deeplabcut.filterpredictions(config_path, videos)
deeplabcut.create_labeled_video(config_path, videos)
deeplabcut.plot_trajectories(config_path, videos)
```

Check the current API and version before running the example. The old
notebook includes `%tensorflow_version 1.x`, Colab Drive mounting, and
`/content/...` paths. Those are Google Colab-specific / historical cells;
they are **not** directly executable in a current Kaggle notebook.

### Video downsampling

The repository's original guidance calls `deeplabcut.DownSampleVideo` before
training. The width and height should reflect the video orientation and
project needs. The original example uses:

```python
import deeplabcut
deeplabcut.DownSampleVideo(
    "/path/to/input_video.mp4",
    width=360,
    height=640,
    outsuffix="cropped",
)
```

Review the output video dimensions and update the paths in the DLC project
configuration before extracting frames/training.

## Run OpenPose

The retained notebook is
`src/openpose/2d/openpose_video_analysis.ipynb`. It clones the CMU OpenPose
repository, builds the native executable, runs it on videos, writes frame
JSON files, and converts the output AVI to MP4 with `ffmpeg`.

The core custom-video command used by that notebook is:

```bash
./build/examples/openpose/openpose.bin \
  --video /path/to/input_video.mp4 \
  --write_json /path/to/output_json/ \
  --display 0 \
  --write_video /path/to/openpose_labeled.avi
```

```bash
ffmpeg -y -i /path/to/openpose_labeled.avi /path/to/openpose_labeled.mp4
```

OpenPose must first be built with a compatible CMake/Caffe/OpenCV/CUDA
toolchain, or supplied as a prebuilt binary with its model weights. The
original notebook uses a historical CUDA/Caffe/CMake setup; a successful
build is dependent on the host image and is not guaranteed on modern cloud
runtimes.

## Run 3D DeepLabCut

The two-camera 3D calibration, undistortion and triangulation instructions
are retained in [`src/deeplabcut/3d/README.md`](src/deeplabcut/3d/README.md).
Important requirements from that workflow:

- Use two cameras and collect paired checkerboard calibration images.
- Keep camera image pairs correctly numbered and named with camera labels.
- Use the same camera names in the 3D project configuration and video names.
- Set the 2D project paths, body-part names, selected snapshots and skeleton
  consistently in the 3D configuration.
- Calibrate, inspect undistortion, then triangulate synchronized video pairs.

The exact Python calls and configuration keys are version-sensitive; use the
installed DeepLabCut version's current 3D documentation alongside the
repository notes.

## Run the MATLAB gait-analysis stage

The five variants are kept separate under
`src/gait_analysis/matlab/`. Open MATLAB, change its Current Folder to the
variant you need, and run:

```matlab
OpenPoseGaitAnalysis_JS
```

The scripts prompt for frame-wise JSON files and videos, open interactive
review windows, and save intermediate/final `.mat` structures. The 2D
variants request a scaling distance; the 3D wrapper skips scaling because
its source comments indicate checkerboard scaling was already applied.

This stage is not executable as-is in Python or Kaggle. The `.m` source files
have been preserved without algorithm conversion. See
[`src/gait_analysis/README.md`](src/gait_analysis/README.md).

## Run on Kaggle

Kaggle is appropriate for Python notebooks and video/model workloads when
the required packages and native dependencies can be installed. It is not
a direct replacement for MATLAB's interactive GUI stage.

### 1. Create the Kaggle notebook and attach files

1. Open [Kaggle Notebooks](https://www.kaggle.com/code) and create a Python notebook.
2. In **Settings**, enable **Internet** for package installation or cloning.
3. Under **Accelerator**, select an available GPU for DeepLabCut inference/training.
4. Add your videos and any existing DeepLabCut project folder as Kaggle Dataset
   inputs using the notebook's **Add Input** control.
5. Upload this repository as a Kaggle Dataset, or clone it into the writable
   working directory if Internet is enabled.

Kaggle mounts dataset inputs read-only under `/kaggle/input/`; use
`/kaggle/working/` for generated files. Kaggle documents notebook settings,
input data sources and package installation in its
[notebook guide](https://www.kaggle.com/docs/notebooks).

### 2. Make the restructured repository available in Kaggle

There are two supported ways to do this:

**Option A — attach the ZIP as a Kaggle Dataset.** Upload
`Markerless-Tracking-restructured.zip` as a Kaggle Dataset and add that dataset
under the notebook's **Input** panel. Then extract it to writable storage:

```python
!unzip -q /kaggle/input/<repository-dataset-slug>/Markerless-Tracking-restructured.zip -d /kaggle/working/
```

**Option B — clone after you push this restructured folder to GitHub.** Replace
the placeholder with the GitHub URL where you publish the restructured version
(do not clone the original upstream repository until the restructured files
have been pushed there):

```python
!git clone https://github.com/<your-account>/<your-restructured-repo>.git /kaggle/working/Markerless-Tracking-restructured
```

Set the paths according to the route you used:

```python
from pathlib import Path

# ZIP route:
REPO = Path("/kaggle/working/Markerless-Tracking-restructured")
# Git route: point REPO at the directory you used in `git clone`.

WORK = Path("/kaggle/working/markerless-results")
WORK.mkdir(parents=True, exist_ok=True)
assert (REPO / "README.md").is_file(), f"Repository not found at {REPO}"
```

### 3. Run the Python CSV-to-JSON converter

For the included example CSV:

```python
!python {REPO}/src/conversion/dlc_3d_csv_to_openpose_json.py \
  {REPO}/content/sample_data/dlc_3d_csv_to_openpose_json/temp1.csv \
  --output-dir {WORK}/dlc_3d_json
```

For your own video-derived data, attach the CSV as a Kaggle Dataset and
replace the input path with `/kaggle/input/<your-dataset>/<your-file>.csv`.
Download the results from the notebook's Output panel or zip them:

```python
!cd /kaggle/working && zip -qr markerless-results.zip markerless-results
```

### 4. Run DeepLabCut in Kaggle

First check the runtime and GPU:

```python
import sys
import torch
print(sys.version)
print("PyTorch:", torch.__version__)
print("CUDA available:", torch.cuda.is_available())
```

Current DeepLabCut releases support Python 3.10–3.12; check that the Kaggle
image's Python version is in that range before installing. Then install the
headless package (Internet must be enabled):

```python
!pip install deeplabcut
```

If a model or feature requires optional dependencies, follow the matching
extra in the [official installation guide](https://deeplabcut.github.io/DeepLabCut/docs/installation.html).
Do not blindly reinstall PyTorch in Kaggle; its preinstalled CUDA/PyTorch
combination may already be configured for the selected accelerator.

Example: use a video attached as a Dataset and save the DLC project under
`/kaggle/working/`:

```python
import os
from pathlib import Path
os.environ["DLClight"] = "True"  # set before importing DeepLabCut in headless sessions

import deeplabcut

VIDEO = Path("/kaggle/input/<video-dataset-slug>/input_video.mp4")
OUT = Path("/kaggle/working/dlc-project")
config_path = deeplabcut.create_pretrained_project(
    "KaggleMarkerless", "Researcher", [str(VIDEO)],
    model="full_human", working_directory=str(OUT), copy_videos=True,
)
```

For custom training, attach the *complete* labelled DeepLabCut project as a
Dataset, copy it to writable working storage, then update `config.yaml`'s
`project_path` if it still points to the original computer:

```python
import shutil
from pathlib import Path

SOURCE_PROJECT = Path("/kaggle/input/<project-dataset-slug>/<project-folder>")
PROJECT = Path("/kaggle/working/<project-folder>")
shutil.copytree(SOURCE_PROJECT, PROJECT, dirs_exist_ok=True)
config_path = PROJECT / "config.yaml"
print(config_path)
```

After confirming the configuration and installed DeepLabCut API version,
follow the custom-training sequence in the earlier section. Labelling frames
is interactive; do that on a local desktop with a supported DeepLabCut GUI,
then upload the labelled project to Kaggle for GPU training. The original
notebook's `google.colab` imports, Drive paths, `/content/` paths,
`google.colab.files`, and `%tensorflow_version 1.x` must be replaced or
removed for Kaggle.

### 5. OpenPose on Kaggle

The repository's OpenPose notebook compiles a large native C++ application
and downloads/builds Caffe. This is much more fragile than installing a
Python wheel and depends on CMake, CUDA, cuDNN, OpenCV, compiler, Caffe and
model-weight compatibility. It may be possible to compile in a suitably
configured Kaggle GPU image, but the original notebook's historical build
commands are not guaranteed to work with Kaggle's changing container.

**Recommended Kaggle route:** build OpenPose in a compatible Ubuntu/CUDA
environment first, then attach the built OpenPose directory (including
model weights) as a Kaggle Dataset. Invoke its `openpose.bin` against videos
in `/kaggle/input/` and write JSON/video results into `/kaggle/working/`.
The official OpenPose installation prerequisites are documented
[here](https://github.com/CMU-Perceptual-Computing-Lab/openpose/blob/master/doc/installation/1_prerequisites.md).

### 6. MATLAB gait-analysis stage

The included `OpenPoseGaitAnalysis_JS.m` functions depend on MATLAB GUI
dialogs and interactive figure controls. They cannot be run directly inside
a standard Python Kaggle notebook. Run this stage in MATLAB locally after
downloading the JSON/video outputs from Kaggle. The source repository does
not contain a Python port of these MATLAB calculations.

## Inputs and outputs

- **Inputs:** videos, trained/project `config.yaml` and model snapshots,
  calibration images and paired camera videos for 3D, DeepLabCut CSV files,
  and OpenPose frame JSON files.
- **Python outputs:** JSON files per frame, DeepLabCut prediction CSV/HDF5
  data, trajectory plots, and labeled videos.
- **MATLAB outputs:** `.mat` structures and the gait parameter outputs
  generated by the selected variant's original MATLAB code.
- **Sample assets:** `content/sample_data/` contains example files, including
  a 3D CSV/JSON conversion sample set and several MATLAB `.mat` examples.

## Troubleshooting and limitations

| Issue | Guidance |
|---|---|
| `google.colab` import fails on Kaggle | Remove Colab Drive/file-download cells; use `/kaggle/input/` and `/kaggle/working/`. |
| `%tensorflow_version 1.x` is not recognized | This is Colab-specific and historical. Current DLC is PyTorch-first; use a matching current API/environment or reproduce the old TensorFlow stack separately. |
| DLC cannot write to `/kaggle/input/` | Copy the full project to `/kaggle/working/` and update `project_path`. |
| `torch.cuda.is_available()` is `False` | Check that Kaggle Accelerator is set to GPU and inspect installed PyTorch/CUDA compatibility. |
| OpenPose build fails | Check CUDA/cuDNN, CMake, OpenCV, Caffe and compiler compatibility; use a prebuilt binary from a matching Ubuntu environment. |
| Gait MATLAB code cannot run in a Python notebook | Run the `.m` workflow in MATLAB. It has not been ported to Python. |
| Missing input videos or model weights | Add them as Kaggle Datasets / inputs; the repository does not include every user's video or trained project. |

## References

- [PanEcho](https://github.com/CarDS-Yale/PanEcho) — reference for research-repository organization.
- [DeepLabCut documentation](https://deeplabcut.github.io/DeepLabCut/)
- [OpenPose GitHub](https://github.com/CMU-Perceptual-Computing-Lab/openpose)
- [Kaggle Notebooks documentation](https://www.kaggle.com/docs/notebooks)
