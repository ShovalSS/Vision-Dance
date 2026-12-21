# R01 – baseline

`session_20261201_104230` · notebook: this version of the code was not saved separately

**What changed:** Baseline: 32 filters, dropout 0.20, L2 0.001, `min_frames=20`, short clips brought to 31 frames by edge padding.

**Observation:** Starting point. Strong overfitting: validation loss stops improving after epoch 13.

| Parameter | Value |
|:--|:--|
| Dataset | v1, 535 train / 149 val / 144 test clips |
| `min_frames` | 20 |
| Features per frame | 198 |
| Filters / kernel / dilations | 32 / 3 / [1, 2, 4] |
| Dropout / L2 | 0.2 / 0.001 |
| Flip augmentation | no |
| Seed | 42 |
| Parameters in the model | 25,701 |
| Best epoch / epochs run | 13 / 28 |

**Test accuracy 70.14%, macro-F1 0.723**, best validation loss 1.517

| F1 balance | F1 echappe | F1 pirouette | F1 sissonne | F1 none |
|:--:|:--:|:--:|:--:|:--:|
| 0.580 | 0.516 | 0.897 | 0.822 | 0.800 |

![training curves](training_curves.png)
![confusion matrix](confusion_matrix_test.png)
