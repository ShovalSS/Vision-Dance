# R19 – series B seed42

`session_20261201_175200` · notebook: `train_tcn_6`

**What changed:** All 11 face landmarks removed. 204 → 138 features.

| Parameter | Value |
|:--|:--|
| Dataset | v1, 567 train / 166 val / 161 test clips |
| `min_frames` | 14 |
| Features per frame | 138 |
| Filters / kernel / dilations | 16 / 3 / [1, 2, 4] |
| Dropout / L2 | 0.35 / 0.005 |
| Flip augmentation | yes |
| Seed | 42 |
| Parameters in the model | 7,285 |
| Best epoch / epochs run | 81 / 96 |

**Test accuracy 81.37%, macro-F1 0.816**, best validation loss 0.605

| F1 balance | F1 echappe | F1 pirouette | F1 sissonne | F1 none |
|:--:|:--:|:--:|:--:|:--:|
| 0.709 | 0.727 | 0.828 | 0.866 | 0.952 |

![training curves](training_curves.png)
![confusion matrix](confusion_matrix_test.png)
