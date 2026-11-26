# Environment notes

This repository intentionally does not provide one universal
`requirements.txt`: the workflows do not share one software stack.

- CSV-to-JSON conversion scripts use only the Python standard library.
- DeepLabCut installation depends on the selected DeepLabCut engine, Python,
  PyTorch/TensorFlow and CUDA versions. Follow the current official guide:
  https://deeplabcut.github.io/DeepLabCut/docs/installation.html
- The OpenPose notebook builds a native C++/Caffe/CUDA application. Follow
  the official build requirements rather than treating it as a pip-only
  Python dependency: https://github.com/CMU-Perceptual-Computing-Lab/openpose
- Gait analysis is implemented in MATLAB `.m` files. Review MATLAB release
  and toolbox compatibility for your environment.

The original notebooks include historical environment commands (including
TensorFlow 1.x Colab magic). Do not assume those commands match current
Kaggle or current DeepLabCut environments; the root README explains the
safer current workflow and the historical limitations.
