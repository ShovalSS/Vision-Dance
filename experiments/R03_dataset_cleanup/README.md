# R03 – dataset cleanup

`session_20261201_120641` · notebook: this version of the code was not saved separately

**What changed:** Dataset clean-up (train 546 → 553 valid clips). No parameter changed.

**Observation:** Same configuration as R02 on the corrected zip.

| Parameter | Value |
|:--|:--|
| Dataset | v1, 553 train / 163 val / 152 test clips |
| `min_frames` | 14 |
| Features per frame | 198 |
| Filters / kernel / dilations | 32 / 3 / [1, 2, 4] |
| Dropout / L2 | 0.2 / 0.001 |
| Flip augmentation | no |
| Seed | 42 |
| Parameters in the model | 25,701 |
| Best epoch / epochs run | 16 / 31 |

**Test accuracy 73.68%, macro-F1 0.739**, best validation loss 1.510

| F1 balance | F1 echappe | F1 pirouette | F1 sissonne | F1 none |
|:--:|:--:|:--:|:--:|:--:|
| 0.611 | 0.561 | 0.810 | 0.861 | 0.852 |

![training curves](training_curves.png)
![confusion matrix](confusion_matrix_test.png)
