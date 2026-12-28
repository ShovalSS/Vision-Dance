# KF3 – aspect-ratio and frame-rate correction (two identical runs)

`session_groupkfold5_aspect_fps_20261226_132202` and `session_groupkfold5_aspect_fps_20261226_165535` · notebook `train_tcn_10_aspect_fps` · dataset v2

**What changed:** two corrections in the feature calculation, following a comment from the project advisor. The folds, the test set and the model are the same as in KF2.

1. **Aspect ratio.** MediaPipe gives x relative to the frame width and y relative to the frame height. In a 16:9 video the skeleton was therefore squeezed horizontally, and angles were wrong. x and z are now multiplied by width / height. In the three clips checked, the largest knee-angle error was 32.0°, 9.8° and 4.0° before the correction and at most 0.05° after it.
2. **Frame rate.** Velocity was the difference between two frames, so the same movement looked slower at 60 fps than at 30 fps. Velocity is now per second. In the 17 clips filmed at 60 fps, the ratio between the speed at 60 fps and at 30 fps (1.0 = identical) changed from 0.58 to 1.16 (median).

The notebook was run twice with the same code, data and seed (42).

| Fold | Run 1: val. accuracy | Macro-F1 | Best epoch / run | Run 2: val. accuracy | Macro-F1 | Best epoch / run |
|:--:|:--:|:--:|:--:|:--:|:--:|:--:|
| 1 | 73.97% | 0.745 | 32 / 47 | 72.60% | 0.726 | 46 / 61 |
| 2 | 87.32% | 0.874 | 75 / 90 | 88.73% | 0.886 | 79 / 94 |
| 3 | 87.23% | 0.871 | 75 / 90 | 85.82% | 0.858 | 97 / 112 |
| 4 | 86.62% | 0.866 | 107 / 122 | 86.62% | 0.867 | 72 / 87 |
| 5 | 75.88% | 0.740 | 14 / 29 | 86.47% | 0.875 | 102 / 117 |
| **Mean ± std** | **82.21% ± 6.68%** | **0.819 ± 0.070** |  | **84.05% ± 6.49%** | **0.843 ± 0.066** | |

Test ensemble: run 1 **92.16%** (141/153), macro-F1 0.923; run 2 **92.81%** (142/153), macro-F1 0.930

| Class | Run 1: CV F1 | Run 1: test F1 | Run 2: CV F1 | Run 2: test F1 |
|:--|:--:|:--:|:--:|:--:|
| `balance` | 0.824 | 0.941 | 0.849 | 0.923 |
| `echappe` | 0.796 | 0.882 | 0.825 | 0.901 |
| `pirouette` | 0.845 | 0.939 | 0.844 | 0.960 |
| `sissonne` | 0.826 | 0.906 | 0.886 | 0.935 |
| `none` | 0.807 | 0.946 | 0.805 | 0.930 |

**How to read it.** Two identical runs differ by about 2 percentage points, and KF2 (83.17%) lies between them. One run is therefore not enough to tell if the corrections help; this is why KF4 repeats the comparison with 5 seeds. In KF1–KF3 the validation fold is also used for early stopping, so these results are slightly optimistic; this is also changed in KF4.

The correction was checked in the last cells of the notebook. Frame rate and aspect ratio of every clip: [`clip_fps_aspect.csv`](clip_fps_aspect.csv). The notebook keeps the output of run 2 only.

### Run 1
![learning curves](run1_20261226_132202/learning_curves_5_folds.png)
![out-of-fold confusion matrix](run1_20261226_132202/confusion_matrix_oof.png)
![test confusion matrix](run1_20261226_132202/confusion_matrix_test.png)

### Run 2
![learning curves](run2_20261226_165535/learning_curves_5_folds.png)
![out-of-fold confusion matrix](run2_20261226_165535/confusion_matrix_oof.png)
![test confusion matrix](run2_20261226_165535/confusion_matrix_test.png)
