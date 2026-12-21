# KF2 – 5-fold cross-validation, split by source video

`session_groupkfold5_20261221_104142` · notebook `train_tcn_9_k_folds_new_dataset` · dataset v2

**What changed:** dataset v2, and `StratifiedGroupKFold` with the source video as the group, so a source video is never in both training and validation. 741 clips from 164 source videos in the folds; 153 clips from 35 other source videos in the test set. Nothing in the model was changed.

Model configuration: identical to series C (150 features, 16 filters, dropout 0.35, L2 0.005, flip augmentation, seed 42). Five models are trained, and their probabilities are averaged on the test set (soft voting).

| Fold | Val. accuracy | Val. macro-F1 | Best epoch / run |
|:--:|:--:|:--:|:--:|
| 1 | 76.03% | 0.763 | 50 / 65 |
| 2 | 87.32% | 0.873 | 74 / 89 |
| 3 | 90.78% | 0.908 | 72 / 87 |
| 4 | 78.17% | 0.782 | 73 / 88 |
| 5 | 83.53% | 0.839 | 65 / 80 |
| **Mean ± std** | **83.17% ± 6.15%** | **0.833 ± 0.061** | |

Test ensemble: **93.46%** (143/153), macro-F1 0.936

| Class | CV (out-of-fold) F1 | Test ensemble F1 |
|:--|:--:|:--:|
| `balance` | 0.850 | 0.941 |
| `echappe` | 0.792 | 0.899 |
| `pirouette` | 0.857 | 0.960 |
| `sissonne` | 0.849 | 0.921 |
| `none` | 0.813 | 0.959 |

**How to read it.** The cross-validation result (83.2%) is lower than in KF1 (95.5%) because the leakage was removed, not because the model got worse. The two test results (85.7% and 93.5%) were measured on **different test sets** and cannot be compared directly. The new test set holds only 35 source videos, so its result depends strongly on which videos they are; the cross-validation mean and its spread are the more careful estimate for new videos.

An earlier start of this notebook (`session_groupkfold5_20261221_102259`) stopped before producing results and is not included.

![learning curves](learning_curves_5_folds.png)
![out-of-fold confusion matrix](confusion_matrix_oof.png)
![test confusion matrix](confusion_matrix_test.png)
