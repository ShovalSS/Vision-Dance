# R14 – series A seed42

`session_20261201_152148` · notebook: `train_tcn_5`

**What changed:** Same configuration as series M on the extended dataset (échappé and pirouette clips added: 868 → 894 valid clips).

| Parameter | Value |
|:--|:--|
| Dataset | v1, 567 train / 166 val / 161 test clips |
| `min_frames` | 14 |
| Features per frame | 204 |
| Filters / kernel / dilations | 16 / 3 / [1, 2, 4] |
| Dropout / L2 | 0.35 / 0.005 |
| Flip augmentation | yes |
| Seed | 42 |
| Parameters in the model | 8,341 |
| Best epoch / epochs run | 67 / 82 |

**Test accuracy 84.47%, macro-F1 0.851**, best validation loss 0.715

| F1 balance | F1 echappe | F1 pirouette | F1 sissonne | F1 none |
|:--:|:--:|:--:|:--:|:--:|
| 0.725 | 0.807 | 0.881 | 0.923 | 0.918 |

![training curves](training_curves.png)
![confusion matrix](confusion_matrix_test.png)
