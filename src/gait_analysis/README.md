# Gait analysis workflows

The source repository contains five MATLAB variants. They are intentionally
kept separate because their landmark counts, coordinate assumptions, scaling
steps, and processing functions differ. The `.m` files are copied from the
original repository without changing their algorithms.

| Folder | Intended data/workflow |
|---|---|
| `matlab/openpose_2d_body25/` | OpenPose BODY_25 2D tracking (25 landmarks) |
| `matlab/deeplabcut_2d_ankles/` | DeepLabCut 2D ankle-only workflow |
| `matlab/deeplabcut_anipose_2d_4_keypoints/` | 2D RAnkle, LAnkle, RKnee, LKnee |
| `matlab/deeplabcut_anipose_2d_5_keypoints/` | 2D RAnkle, LAnkle, RKnee, LKnee, Hip |
| `matlab/deeplabcut_3d_coordinates/` | 3D coordinates from the two-camera DeepLabCut workflow |

## Running a MATLAB gait-analysis variant

1. Open MATLAB and set the Current Folder to the desired variant directory.
2. Make sure the JSON frame files, original video, and labeled video you want
   to process are available to the MATLAB file-selection dialogs.
3. Run `OpenPoseGaitAnalysis_JS` in the MATLAB Command Window.
4. Follow the dialogs to select the JSON files and videos. The 2D variants
   also request a real-world scaling distance. The 3D wrapper explicitly
   skips the scaling dialog because the source comments say 3D scale was
   already obtained from checkerboard calibration.
5. Inspect the generated `.mat` outputs and review heel-strike/toe-off events
   in the interactive plots before interpreting gait parameters.

These functions use MATLAB facilities such as `VideoReader`, `uigetfile`,
`inputdlg`, graphics/UI controls, and signal-processing functions including
`findpeaks`, `butter`, and `filtfilt`. Exact toolbox requirements should be
checked against the MATLAB release and installation available to you.

**Python/Kaggle note:** these MATLAB files are not Python modules and are not
run by the Python commands in the root README. Kaggle is suitable for the
Python notebook and CSV/JSON conversion portions; the interactive gait
analysis stage remains a MATLAB workflow unless it is separately ported.
