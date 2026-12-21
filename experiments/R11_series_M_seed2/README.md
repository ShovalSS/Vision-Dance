# R11 – series M seed2

`session_20261201_142258` · notebook: `train_tcn_3`

**What changed:** R06 configuration repeated with 5 seeds, to see how much of a result is luck.

| Parameter | Value |
|:--|:--|
| Dataset | v1, 553 train / 163 val / 152 test clips |
| `min_frames` | 14 |
| Features per frame | 204 |
| Filters / kernel / dilations | 16 / 3 / [1, 2, 4] |
| Dropout / L2 | 0.35 / 0.005 |
| Flip augmentation | yes |
| Seed | 2 |
| Parameters in the model | 8,341 |
| Best epoch / epochs run | 92 / 107 |

**Test accuracy 84.87%, macro-F1 0.852**, best validation loss 0.566

| F1 balance | F1 echappe | F1 pirouette | F1 sissonne | F1 none |
|:--:|:--:|:--:|:--:|:--:|
| 0.789 | 0.759 | 0.913 | 0.899 | 0.900 |

![training curves](training_curves.png)
![confusion matrix](confusion_matrix_test.png)
