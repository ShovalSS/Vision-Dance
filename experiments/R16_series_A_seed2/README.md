# R16 – series A seed2

`session_20261201_153610` · notebook: `train_tcn_5`

**What changed:** Same configuration as series M on the extended dataset (échappé and pirouette clips added: 868 → 894 valid clips).

| Parameter | Value |
|:--|:--|
| Dataset | v1, 567 train / 166 val / 161 test clips |
| `min_frames` | 14 |
| Features per frame | 204 |
| Filters / kernel / dilations | 16 / 3 / [1, 2, 4] |
| Dropout / L2 | 0.35 / 0.005 |
| Flip augmentation | yes |
| Seed | 2 |
| Parameters in the model | 8,341 |
| Best epoch / epochs run | 75 / 90 |

**Test accuracy 86.34%, macro-F1 0.865**, best validation loss 0.662

| F1 balance | F1 echappe | F1 pirouette | F1 sissonne | F1 none |
|:--:|:--:|:--:|:--:|:--:|
| 0.778 | 0.833 | 0.871 | 0.912 | 0.933 |

![training curves](training_curves.png)
![confusion matrix](confusion_matrix_test.png)
