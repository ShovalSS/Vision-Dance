# R08 – dropout 030

`session_20261201_135511` · notebook: `train_tcn_4`

**What changed:** Filters back to 16; dropout 0.35 → 0.30.

**Observation:** Worse than R06. Dropout returned to 0.35.

| Parameter | Value |
|:--|:--|
| Dataset | v1, 553 train / 163 val / 152 test clips |
| `min_frames` | 14 |
| Features per frame | 204 |
| Filters / kernel / dilations | 16 / 3 / [1, 2, 4] |
| Dropout / L2 | 0.3 / 0.005 |
| Flip augmentation | yes |
| Seed | 42 |
| Parameters in the model | 8,341 |
| Best epoch / epochs run | 57 / 72 |

**Test accuracy 80.92%, macro-F1 0.811**, best validation loss 0.678

| F1 balance | F1 echappe | F1 pirouette | F1 sissonne | F1 none |
|:--:|:--:|:--:|:--:|:--:|
| 0.771 | 0.640 | 0.913 | 0.795 | 0.933 |

![training curves](training_curves.png)
![confusion matrix](confusion_matrix_test.png)
