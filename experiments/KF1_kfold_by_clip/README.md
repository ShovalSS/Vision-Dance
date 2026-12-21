# KF1 – 5-fold cross-validation, split by clip

`session_kfold5_20261206_075858` · notebook `train_tcn_8_k_folds` · dataset v1

**What changed:** one fixed train/validation split was replaced by `StratifiedKFold` over train + validation (733 clips). The test set (161 clips) stays outside the folds.

Model configuration: identical to series C (150 features, 16 filters, dropout 0.35, L2 0.005, flip augmentation, seed 42). Five models are trained, and their probabilities are averaged on the test set (soft voting).

| Fold | Val. accuracy | Val. macro-F1 | Best epoch / run |
|:--:|:--:|:--:|:--:|
| 1 | 93.20% | 0.926 | 126 / 141 |
| 2 | 99.32% | 0.993 | 124 / 139 |
| 3 | 95.92% | 0.959 | 99 / 114 |
| 4 | 91.78% | 0.913 | 94 / 109 |
| 5 | 97.26% | 0.973 | 139 / 150 |
| **Mean ± std** | **95.50% ± 3.04%** | **0.953 ± 0.033** | |

Test ensemble: **85.71%** (138/161), macro-F1 0.860

| Class | CV (out-of-fold) F1 | Test ensemble F1 |
|:--|:--:|:--:|
| `balance` | 0.951 | 0.750 |
| `echappe` | 0.967 | 0.889 |
| `pirouette` | 0.937 | 0.847 |
| `sissonne` | 0.930 | 0.912 |
| `none` | 0.979 | 0.900 |

> **Known limitation.** Folds were drawn by clip, so clips cut from the same source video could be in training and in validation at the same time. The 95.5% is therefore too optimistic. This was corrected in [KF2](../KF2_kfold_by_source_video).

![learning curves](learning_curves_5_folds.png)
![out-of-fold confusion matrix](confusion_matrix_oof.png)
![test confusion matrix](confusion_matrix_test.png)
