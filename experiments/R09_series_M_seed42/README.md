# R09 – series M seed42

`session_20261201_141620` · notebook: `train_tcn_3`

**What changed:** R06 configuration repeated with 5 seeds, to see how much of a result is luck.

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
| Best epoch / epochs run | 74 / 89 |

**Test accuracy 84.21%, macro-F1 0.848**, best validation loss 0.665

| F1 balance | F1 echappe | F1 pirouette | F1 sissonne | F1 none |
|:--:|:--:|:--:|:--:|:--:|
| 0.767 | 0.767 | 0.913 | 0.892 | 0.900 |

![training curves](training_curves.png)
![confusion matrix](confusion_matrix_test.png)
