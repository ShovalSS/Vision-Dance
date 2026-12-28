# KF5 – training on UJAnnChor only

`session_tcn11_20261227_060527` · notebook `train_tcn_11` · dataset v3

**What changed:** the dataset. All clips now come from one public dataset, UJAnnChor, with its official train / test split; clips from YouTube and the AIST Dance Video Database are no longer used. Why and how: [`data/`](../../data). The model (150 features, seed 42), the KF3 corrections and the separate early-stopping videos are unchanged.

Two different questions are measured:

* **New videos** – 5 folds by source video on the 1,467 training clips, and the official test (324 clips from 47 other videos).
* **New works** – 5 folds by choreographic work (ballet production) on all 1,791 clips. The measured works never appear in training. This is the harder check.

| Check | Accuracy | Macro-F1 | `balance` | `echappe` | `pirouette` | `sissonne` | `none` |
|:--|:--:|:--:|:--:|:--:|:--:|:--:|:--:|
| New videos (cross-validation) | **91.41%** | 0.917 | 0.947 | 0.930 | 0.901 | 0.947 | 0.859 |
| New videos (official test) | **92.90%** | 0.934 | 0.975 | 0.969 | 0.906 | 0.923 | 0.897 |
| New works (cross-validation) | **83.42%** | 0.839 | 0.881 | 0.900 | 0.891 | 0.787 | 0.735 |

New videos, by fold:

| Fold | Train / stop / measured clips | Accuracy | Macro-F1 | Best epoch |
|:--:|:--:|:--:|:--:|:--:|
| 1 | 1012 / 151 / 304 | 92.43% | 0.924 | 134 |
| 2 | 989 / 180 / 298 | 89.26% | 0.893 | 59 |
| 3 | 1043 / 135 / 289 | 92.39% | 0.932 | 123 |
| 4 | 986 / 178 / 303 | 91.42% | 0.919 | 120 |
| 5 | 1018 / 176 / 273 | 91.58% | 0.914 | 111 |

New works, by fold:

| Fold | Works measured | Clips | Accuracy | Best epoch |
|:--:|:--|:--:|:--:|:--:|
| 1 | BLU FPM LCM PHD | 435 | 83.9% | 86 |
| 2 | ACM BAS ESM HAF SOL | 264 | 89.4% | 64 |
| 3 | OD2 PAR SWA TCM | 290 | 61.4% | 67 |
| 4 | AUR KIT LUC | 560 | 90.4% | 72 |
| 5 | BRO FRA LIF SAT TMM | 242 | 86.4% | 78 |

**How to read it.** The accuracy on new videos is higher than on dataset v2, but the two datasets are different, so this is not a direct comparison. On new works it falls to 83.4%. Fold 3 is the lowest (61.4%). The weakest points are *tour en l'air* (class `none`), often classified as a pirouette, and sissonne in works that were not in training. This led to the hip-height features (KF6).

A first attempt at the new-works check stopped, because the automatic division left one fold with only 6 échappé training clips. The works were then divided by clip counts (`work_folds` in the notebook).

![new videos, cross-validation](confusion_matrix_new_videos_cv.png)
![official test](confusion_matrix_test.png)
![new works, cross-validation](confusion_matrix_new_works_cv.png)
