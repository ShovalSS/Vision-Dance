# R23 – series B seed4

`session_20261201_181044` · notebook: `train_tcn_6`

**What changed:** All 11 face landmarks removed. 204 → 138 features.

| Parameter | Value |
|:--|:--|
| Dataset | v1, 567 train / 166 val / 161 test clips |
| `min_frames` | 14 |
| Features per frame | 138 |
| Filters / kernel / dilations | 16 / 3 / [1, 2, 4] |
| Dropout / L2 | 0.35 / 0.005 |
| Flip augmentation | yes |
| Seed | 4 |
| Parameters in the model | 7,285 |
| Best epoch / epochs run | 85 / 100 |

**Test accuracy 77.02%, macro-F1 0.769**, best validation loss 0.804

| F1 balance | F1 echappe | F1 pirouette | F1 sissonne | F1 none |
|:--:|:--:|:--:|:--:|:--:|
| 0.723 | 0.618 | 0.780 | 0.886 | 0.836 |

![training curves](training_curves.png)
![confusion matrix](confusion_matrix_test.png)
