# R26 – series C seed2

`session_20261201_184009` · notebook: `train_tcn_7`

**What changed:** Two eye landmarks (2, 5) returned, to keep the head *spotting* of the pirouette. 138 → 150 features. **Chosen configuration.**

| Parameter | Value |
|:--|:--|
| Dataset | v1, 567 train / 166 val / 161 test clips |
| `min_frames` | 14 |
| Features per frame | 150 |
| Filters / kernel / dilations | 16 / 3 / [1, 2, 4] |
| Dropout / L2 | 0.35 / 0.005 |
| Flip augmentation | yes |
| Seed | 2 |
| Parameters in the model | 7,477 |
| Best epoch / epochs run | 72 / 87 |

**Test accuracy 86.96%, macro-F1 0.872**, best validation loss 0.654

| F1 balance | F1 echappe | F1 pirouette | F1 sissonne | F1 none |
|:--:|:--:|:--:|:--:|:--:|
| 0.771 | 0.892 | 0.881 | 0.899 | 0.915 |

![training curves](training_curves.png)
![confusion matrix](confusion_matrix_test.png)
