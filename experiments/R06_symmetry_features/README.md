# R06 – symmetry features

`session_20261201_132546` · notebook: `train_tcn_3 (code)`

**What changed:** +6 lower-body features: ankle/knee distances (x, y) and two knee angles. 198 → 204 features.

**Observation:** Aimed at the échappé / sissonne confusion.

| Parameter | Value |
|:--|:--|
| Dataset | v1, 553 train / 163 val / 152 test clips |
| `min_frames` | 14 |
| Features per frame | 204 |
| Filters / kernel / dilations | 16 / 3 / [1, 2, 4] |
| Dropout / L2 | 0.35 / 0.005 |
| Flip augmentation | yes |
| Seed | 42 |
| Parameters in the model | 8,341 |
| Best epoch / epochs run | 71 / 86 |

**Test accuracy 85.53%, macro-F1 0.858**, best validation loss 0.583

| F1 balance | F1 echappe | F1 pirouette | F1 sissonne | F1 none |
|:--:|:--:|:--:|:--:|:--:|
| 0.789 | 0.807 | 0.889 | 0.873 | 0.933 |

![training curves](training_curves.png)
![confusion matrix](confusion_matrix_test.png)
