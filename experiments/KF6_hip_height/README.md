# KF6 – hip height as a feature

`session_tcn12_hip_height` · notebook `train_tcn_12_hip` · dataset v3, training clips only

**What changed:** two features were added, 150 → 152:

1. height of the hips relative to their median height in the clip, in torso lengths;
2. its vertical velocity, per second.

**Why.** The skeleton is centered on the hips in every frame, so the model could not see a jump. *Tour en l'air* (a jump with a turn) looked like a pirouette (a turn on the floor).

Before training, the idea was checked on the skeletons of 15 training videos: the vertical range of the hips alone separates *tour en l'air* from pirouette almost completely (AUC 0.990).

![hip height during the clip](hip_height_curves.png)

**The experiment.** With and without hip height, 3 seeds (42, 1, 2), 5 folds, two checks (new videos, new works): 60 trained networks. Only the 1,467 training clips were used. **The official test set was not touched**, so the feature was chosen by cross-validation alone.

| Mean ± std over 3 seeds | New videos, without | New videos, **with** | New works, without | New works, **with** |
|:--|:--:|:--:|:--:|:--:|
| Accuracy | 91.0% ± 1.4% | 94.8% ± 0.7% | 85.3% ± 1.0% | 89.7% ± 1.0% |
| Macro-F1 | 0.913 | 0.948 | 0.860 | 0.899 |
| F1 `balance` | 0.944 | 0.939 | 0.912 | 0.905 |
| F1 `echappe` | 0.933 | 0.960 | 0.900 | 0.926 |
| F1 `pirouette` | 0.895 | 0.952 | 0.890 | 0.933 |
| F1 `sissonne` | 0.947 | 0.969 | 0.837 | 0.893 |
| F1 `none` | 0.847 | 0.918 | 0.759 | 0.838 |

Macro-F1 improved with every one of the 3 seeds in both checks (paired t-test: p = 0.018 for new videos, 0.013 for new works; only 3 seeds, so these values are a rough indication).

Share of clips classified correctly, by original step (mean of 3 seeds):

| Class | Step in UJAnnChor | Clips | New videos, without | with | New works, without | with |
|:--|:--|:--:|:--:|:--:|:--:|:--:|
| `balance` | Balance | 184 | 92% | 93% | 89% | 88% |
| `echappe` | EchappeSecond | 302 | 95% | 97% | 90% | 92% |
| `none` | CabrioleDerriere | 52 | 91% | 96% | 91% | 95% |
| `none` | CabrioleDevant | 14 | 98% | 90% | 81% | 88% |
| `none` | Courus | 52 | 72% | 81% | 67% | 72% |
| `none` | ExtDerriere | 53 | 89% | 91% | 90% | 89% |
| `none` | ExtensionSecond | 52 | 96% | 95% | 95% | 95% |
| `none` | GrandJete | 52 | 94% | 94% | 88% | 95% |
| `none` | TourEnLair | 52 | 51% | 97% | 59% | 94% |
| `pirouette` | Pirouette | 327 | 93% | 96% | 92% | 96% |
| `sissonne` | SissonneF | 327 | 93% | 96% | 75% | 83% |

**How to read it.** *Tour en l'air* went from 51% to 97% on new videos and from 59% to 94% on new works. Hip height is therefore part of the TCN movement classification model (KF7). The F1 of `balance`, which has no jump, went down slightly (less than 0.01).

**What was not solved.** The sissonne clips of the work TCM improved only from 5% to 29% when TCM was not in training. *Courus* is still the weakest step (81% on new videos, 72% on new works).

![by step](recall_by_step.png)
![new works confusion matrix](confusion_matrix_new_works.png)

Files: [`all_runs.csv`](all_runs.csv), [`summary.csv`](summary.csv), [`macro_f1_by_seed.csv`](macro_f1_by_seed.csv), [`recall_by_step.csv`](recall_by_step.csv), [`predictions_all_runs.csv`](predictions_all_runs.csv) (the prediction of every clip in all 12 runs). The notebook did not save the model files.
