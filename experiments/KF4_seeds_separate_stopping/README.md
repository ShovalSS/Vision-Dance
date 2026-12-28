# KF4 – with and without the correction, 5 seeds, separate early-stopping videos

`session_seeds_innerstop_20261226_173424` · notebook `train_tcn_10_aspect_fps` (last part) · dataset v2

**What changed:** the evaluation method, not the model.

* **Separate early-stopping videos.** In every fold, about 15% of the training source videos are set aside for early stopping and the learning-rate schedule. The measured fold is used only for measuring.
* **5 seeds** (42, 1, 2, 3, 4) × 5 folds, with the KF3 corrections (`fixed`) and without them (`original`): 50 trained networks.

| Mean ± std over seeds | With the corrections | Without |
|:--|:--:|:--:|
| Cross-validation accuracy | **79.4% ± 1.8%** | 81.2% ± 1.0% |
| Cross-validation macro-F1 | 0.794 ± 0.019 | 0.813 ± 0.011 |
| Test ensemble accuracy | 90.6% ± 1.9% | 92.2% ± 1.0% |
| F1 `balance` | 0.796 ± 0.024 | 0.826 ± 0.025 |
| F1 `echappe` | 0.782 ± 0.021 | 0.782 ± 0.015 |
| F1 `pirouette` | 0.820 ± 0.029 | 0.829 ± 0.016 |
| F1 `sissonne` | 0.859 ± 0.021 | 0.863 ± 0.028 |
| F1 `none` | 0.712 ± 0.051 | 0.764 ± 0.026 |

| Seed | CV, with | CV, without | Test, with | Test, without |
|:--:|:--:|:--:|:--:|:--:|
| 42 | 82.1% | 81.2% | 92.8% | 92.8% |
| 1 | 78.0% | 79.9% | 92.2% | 93.5% |
| 2 | 79.9% | 81.2% | 89.5% | 91.5% |
| 3 | 77.9% | 81.2% | 88.2% | 92.2% |
| 4 | 79.1% | 82.6% | 90.2% | 90.8% |

| Fold (mean of 5 seeds) | 1 | 2 | 3 | 4 | 5 |
|:--|:--:|:--:|:--:|:--:|:--:|
| With the corrections | 73.6% | 85.2% | 79.1% | 75.4% | 83.6% |
| Without | 72.9% | 87.5% | 83.0% | 78.3% | 84.5% |

**How to read it.** The corrections did not raise the accuracy; the mean is even about 2 points lower. The difference is not statistically significant (paired t-test over seeds, p = 0.08). They were kept because they correct a calculation error: angles and speeds now have the same meaning in every video. With separate early-stopping videos the result is lower than in KF2–KF3 (79–81% instead of 82–84%), because the measured fold no longer influences the training. The spread between folds (about 5 points) is larger than between seeds: the result depends mainly on **which videos** are measured, which suggests that the dataset was the limit. This led to dataset v3 (KF5).

Files: [`summary.csv`](summary.csv), [`results_per_fold.csv`](results_per_fold.csv) (all 50 networks), [`results_test.csv`](results_test.csv). The model files were not copied here.
