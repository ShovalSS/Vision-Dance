# R05 – velocity first flip reg

`session_20261201_130312` · notebook: `train_tcn_2`

**What changed:** Velocity computed on the **original** frames, before resampling; horizontal-flip augmentation (train only); filters 32 → 16; dropout 0.20 → 0.35; L2 0.001 → 0.005.

**Observation:** Largest single jump (+9.9 points vs. R04). Several things changed together, so the gain cannot be attributed to one of them.

| Parameter | Value |
|:--|:--|
| Dataset | v1, 553 train / 163 val / 152 test clips |
| `min_frames` | 14 |
| Features per frame | 198 |
| Filters / kernel / dilations | 16 / 3 / [1, 2, 4] |
| Dropout / L2 | 0.35 / 0.005 |
| Flip augmentation | yes |
| Seed | 42 |
| Parameters in the model | 8,245 |
| Best epoch / epochs run | 97 / 112 |

**Test accuracy 81.58%, macro-F1 0.820**, best validation loss 0.664

| F1 balance | F1 echappe | F1 pirouette | F1 sissonne | F1 none |
|:--:|:--:|:--:|:--:|:--:|
| 0.794 | 0.692 | 0.913 | 0.785 | 0.915 |

![training curves](training_curves.png)
![confusion matrix](confusion_matrix_test.png)
