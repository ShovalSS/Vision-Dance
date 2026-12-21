# R02 – min frames 14

`session_20261201_120151` · notebook: this version of the code was not saved separately

**What changed:** `min_frames` 20 → 14.

**Observation:** Short clips (mostly fast pirouettes) are no longer discarded: +33 clips.

| Parameter | Value |
|:--|:--|
| Dataset | v1, 546 train / 163 val / 152 test clips |
| `min_frames` | 14 |
| Features per frame | 198 |
| Filters / kernel / dilations | 32 / 3 / [1, 2, 4] |
| Dropout / L2 | 0.2 / 0.001 |
| Flip augmentation | no |
| Seed | 42 |
| Parameters in the model | 25,701 |
| Best epoch / epochs run | 10 / 25 |

**Test accuracy 71.05%, macro-F1 0.722**, best validation loss 1.466

| F1 balance | F1 echappe | F1 pirouette | F1 sissonne | F1 none |
|:--:|:--:|:--:|:--:|:--:|
| 0.575 | 0.571 | 0.818 | 0.812 | 0.833 |

![training curves](training_curves.png)
![confusion matrix](confusion_matrix_test.png)
