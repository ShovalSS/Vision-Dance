# R15 – series A seed1

`session_20261201_153523` · notebook: `train_tcn_5`

**What changed:** Same configuration as series M on the extended dataset (échappé and pirouette clips added: 868 → 894 valid clips).

| Parameter | Value |
|:--|:--|
| Dataset | v1, 567 train / 166 val / 161 test clips |
| `min_frames` | 14 |
| Features per frame | 204 |
| Filters / kernel / dilations | 16 / 3 / [1, 2, 4] |
| Dropout / L2 | 0.35 / 0.005 |
| Flip augmentation | yes |
| Seed | 1 |
| Parameters in the model | 8,341 |
| Best epoch / epochs run | 69 / 84 |

**Test accuracy 80.75%, macro-F1 0.800**, best validation loss 0.893

| F1 balance | F1 echappe | F1 pirouette | F1 sissonne | F1 none |
|:--:|:--:|:--:|:--:|:--:|
| 0.741 | 0.583 | 0.889 | 0.886 | 0.900 |

![training curves](training_curves.png)
![confusion matrix](confusion_matrix_test.png)
