# R21 – series B seed2

`session_20261201_180726` · notebook: `train_tcn_6`

**What changed:** All 11 face landmarks removed. 204 → 138 features.

| Parameter | Value |
|:--|:--|
| Dataset | v1, 567 train / 166 val / 161 test clips |
| `min_frames` | 14 |
| Features per frame | 138 |
| Filters / kernel / dilations | 16 / 3 / [1, 2, 4] |
| Dropout / L2 | 0.35 / 0.005 |
| Flip augmentation | yes |
| Seed | 2 |
| Parameters in the model | 7,285 |
| Best epoch / epochs run | 85 / 100 |

**Test accuracy 85.09%, macro-F1 0.854**, best validation loss 0.565

| F1 balance | F1 echappe | F1 pirouette | F1 sissonne | F1 none |
|:--:|:--:|:--:|:--:|:--:|
| 0.761 | 0.875 | 0.862 | 0.857 | 0.915 |

![training curves](training_curves.png)
![confusion matrix](confusion_matrix_test.png)
