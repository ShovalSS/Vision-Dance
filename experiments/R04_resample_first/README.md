# R04 – resample first

`session_20261201_121939` · notebook: `train_tcn_1`

**What changed:** Edge padding replaced by linear resampling to 31 frames; velocity computed **after** resampling.

**Observation:** Lower accuracy than R03: stretching the clip distorts the real speed of fast turns.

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

**Test accuracy 71.71%, macro-F1 0.720**, best validation loss 1.522

| F1 balance | F1 echappe | F1 pirouette | F1 sissonne | F1 none |
|:--:|:--:|:--:|:--:|:--:|
| 0.608 | 0.655 | 0.700 | 0.831 | 0.806 |

![training curves](training_curves.png)
![confusion matrix](confusion_matrix_test.png)
