# R07 – filters 24

`session_20261201_133826` · notebook: this version of the code was not saved separately

**What changed:** Filters 16 → 24.

**Observation:** Worse: many `none` clips were classified as échappé. Reverted.

| Parameter | Value |
|:--|:--|
| Dataset | v1, 553 train / 163 val / 152 test clips |
| `min_frames` | 14 |
| Features per frame | 204 |
| Filters / kernel / dilations | 24 / 3 / [1, 2, 4] |
| Dropout / L2 | 0.35 / 0.005 |
| Flip augmentation | yes |
| Seed | 42 |
| Parameters in the model | 15,965 |
| Best epoch / epochs run | 56 / 71 |

**Test accuracy 76.97%, macro-F1 0.773**, best validation loss 0.754

| F1 balance | F1 echappe | F1 pirouette | F1 sissonne | F1 none |
|:--:|:--:|:--:|:--:|:--:|
| 0.800 | 0.636 | 0.909 | 0.827 | 0.694 |

![training curves](training_curves.png)
![confusion matrix](confusion_matrix_test.png)
