# Experiments

30 training sessions: 28 single-model runs and two 5-fold runs. Each folder has the full configuration (`hyperparameters_summary.json`), training curves, the test confusion matrix and a short explanation. All single-model results are also in [`all_runs.csv`](all_runs.csv).

**Fixed in all runs:** 31 frames per clip, 3 TCN blocks (kernel 3, dilations 1-2-4), Adam (learning rate 0.001), batch 32, up to 150 epochs with early stopping (patience 15), learning-rate reduction (patience 6), noise / scale / time-mask augmentation, class weights.

## 1. Development runs (seed 42, dataset v1)

| Run | What changed | Train/Val/Test | Features | Filters | Dropout / L2 | Flip | Test accuracy | Macro-F1 |
|:--|:--|:--:|:--:|:--:|:--:|:--:|:--:|:--:|
| [R01](R01_baseline) | Baseline: 32 filters, dropout 0.20, L2 0.001, `min_frames=20`, short clips brought to 31 frames by edge padding. | 535/149/144 | 198 | 32 | 0.2 / 0.001 | no | 70.14% | 0.723 |
| [R02](R02_min_frames_14) | `min_frames` 20 → 14. | 546/163/152 | 198 | 32 | 0.2 / 0.001 | no | 71.05% | 0.722 |
| [R03](R03_dataset_cleanup) | Dataset clean-up (train 546 → 553 valid clips). No parameter changed. | 553/163/152 | 198 | 32 | 0.2 / 0.001 | no | 73.68% | 0.739 |
| [R04](R04_resample_first) | Edge padding replaced by linear resampling to 31 frames; velocity computed **after** resampling. | 553/163/152 | 198 | 32 | 0.2 / 0.001 | no | 71.71% | 0.720 |
| [R05](R05_velocity_first_flip_reg) | Velocity computed on the **original** frames, before resampling; horizontal-flip augmentation (train only); filters 32 → 16; dropout 0.20 → 0.35; L2 0.001 → 0.005. | 553/163/152 | 198 | 16 | 0.35 / 0.005 | yes | 81.58% | 0.820 |
| [R06](R06_symmetry_features) | +6 lower-body features: ankle/knee distances (x, y) and two knee angles. 198 → 204 features. | 553/163/152 | 204 | 16 | 0.35 / 0.005 | yes | 85.53% | 0.858 |
| [R07](R07_filters_24) | Filters 16 → 24. | 553/163/152 | 204 | 24 | 0.35 / 0.005 | yes | 76.97% | 0.773 |
| [R08](R08_dropout_030) | Filters back to 16; dropout 0.35 → 0.30. | 553/163/152 | 204 | 16 | 0.3 / 0.005 | yes | 80.92% | 0.810 |

The code of R01–R03 and R07 was overwritten in the notebook by later runs and was not saved separately. Their parameters come from the saved session files, and the descriptions of R01–R03 from the project report.

## 2. Seed series (dataset v1)

The same configuration trained with seeds 42, 1, 2, 3, 4, all with 16 filters, dropout 0.35, L2 0.005 and flip augmentation.

| Series | What changed | Runs | Features | Parameters | Test clips | Test accuracy (mean ± std) | Min – max | Macro-F1 |
|:--:|:--|:--:|:--:|:--:|:--:|:--:|:--:|:--:|
| M | R06 configuration repeated with 5 seeds, to see how much of a result is luck. | R09–R13 | 204 | 8,341 | 152 | 81.32 ± 3.18% | 77.6 – 84.9% | 0.817 ± 0.033 |
| A | Same configuration as series M on the extended dataset (échappé and pirouette clips added: 868 → 894 valid clips). | R14–R18 | 204 | 8,341 | 161 | 81.24 ± 5.00% | 73.3 – 86.3% | 0.811 ± 0.056 |
| B | All 11 face landmarks removed. 204 → 138 features. | R19–R23 | 138 | 7,285 | 161 | 80.87 ± 3.27% | 77.0 – 85.1% | 0.811 ± 0.035 |
| C | Two eye landmarks (2, 5) returned, to keep the head *spotting* of the pirouette. 138 → 150 features. **Chosen configuration.** | R24–R28 | 150 | 7,477 | 161 | 82.36 ± 3.19% | 78.9 – 87.0% | 0.827 ± 0.031 |

Differences between the series are smaller than the spread between seeds, so they do not prove that one feature set is better. Series C was chosen because it had the highest mean and the lowest spread of A–C, and a reason related to the movement (head spotting in the pirouette).

Even with a fixed seed, a run is not exactly repeatable: R06 and R09 have the same configuration and data and reached 85.53% and 84.21%.

<details><summary>All 20 runs</summary>

| Run | Series | Seed | Best epoch / run | Val. loss | Test accuracy | Macro-F1 |
|:--|:--:|:--:|:--:|:--:|:--:|:--:|
| [R09](R09_series_M_seed42) | M | 42 | 74 / 89 | 0.665 | 84.21% | 0.848 |
| [R10](R10_series_M_seed1) | M | 1 | 57 / 72 | 0.828 | 77.63% | 0.779 |
| [R11](R11_series_M_seed2) | M | 2 | 92 / 107 | 0.566 | 84.87% | 0.852 |
| [R12](R12_series_M_seed3) | M | 3 | 67 / 82 | 0.624 | 80.92% | 0.812 |
| [R13](R13_series_M_seed4) | M | 4 | 77 / 92 | 0.774 | 78.95% | 0.792 |
| [R14](R14_series_A_seed42) | A | 42 | 67 / 82 | 0.715 | 84.47% | 0.851 |
| [R15](R15_series_A_seed1) | A | 1 | 69 / 84 | 0.893 | 80.75% | 0.800 |
| [R16](R16_series_A_seed2) | A | 2 | 75 / 90 | 0.662 | 86.34% | 0.865 |
| [R17](R17_series_A_seed3) | A | 3 | 54 / 69 | 0.925 | 73.29% | 0.723 |
| [R18](R18_series_A_seed4) | A | 4 | 71 / 86 | 0.734 | 81.37% | 0.817 |
| [R19](R19_series_B_seed42) | B | 42 | 81 / 96 | 0.605 | 81.37% | 0.816 |
| [R20](R20_series_B_seed1) | B | 1 | 70 / 85 | 0.707 | 82.61% | 0.833 |
| [R21](R21_series_B_seed2) | B | 2 | 85 / 100 | 0.565 | 85.09% | 0.854 |
| [R22](R22_series_B_seed3) | B | 3 | 83 / 98 | 0.672 | 78.26% | 0.782 |
| [R23](R23_series_B_seed4) | B | 4 | 85 / 100 | 0.804 | 77.02% | 0.769 |
| [R24](R24_series_C_seed42) | C | 42 | 67 / 82 | 0.678 | 78.88% | 0.789 |
| [R25](R25_series_C_seed1) | C | 1 | 69 / 84 | 0.818 | 81.99% | 0.826 |
| [R26](R26_series_C_seed2) | C | 2 | 72 / 87 | 0.654 | 86.96% | 0.872 |
| [R27](R27_series_C_seed3) | C | 3 | 72 / 87 | 0.695 | 83.85% | 0.838 |
| [R28](R28_series_C_seed4) | C | 4 | 91 / 106 | 0.884 | 80.12% | 0.808 |

</details>

## 3. Five-fold cross-validation

| Run | What changed | Dataset | Cross-validation accuracy | Test ensemble |
|:--|:--|:--:|:--:|:--:|
| [KF1](KF1_kfold_by_clip) | Series C configuration; 5 folds drawn by clip | v1 | 95.50 ± 3.04% | 85.71% (138/161) |
| [KF2](KF2_kfold_by_source_video) | Folds and test set drawn by source video | v2 | 83.17 ± 6.15% | 93.46% (143/153) |

KF1 is affected by clips of the same source video on both sides of the split; see [`data/`](../data). The test results come from different test sets and cannot be compared directly.

## 4. Confounder audit

[`confounder_audit/`](confounder_audit) – does the model rely on clip length or other shortcuts?

## Note on the test set

In stage 1 the test accuracy was looked at after every run, and it guided the next step. These results show the development process, and are not a one-time test on unseen data.
