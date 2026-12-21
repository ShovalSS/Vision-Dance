# Confounder audit of the KF1 ensemble

`confounder_audit_20261216_093206` · notebook `confounder_shortcut_audit` · dataset v1, 161 test clips. No model was trained here; the KF1 ensemble was tested on modified inputs.

**Question:** does the model recognise the movement, or a shortcut such as clip length?

| Experiment | Test accuracy | Change (points) |
|:--|:--:|:--:|
| Baseline (Clean Test Set) | 85.71% | +0.00 |
| Edge Crop 15% (Shorter Context) | 86.34% | +0.62 |
| Edge Crop 25% (Shorter Context) | 87.58% | +1.86 |
| Velocity x0.5 (Simulated Slower) | 85.09% | -0.62 |
| Velocity x2.0 (Simulated Faster) | 78.26% | -7.45 |
| Velocity After Resample (No Dur.) | 85.71% | +0.00 |
| Ablation: NO Velocity (Pos+Leg) | 69.57% | -16.15 |
| Ablation: NO Position (Vel+Leg) | 77.64% | -8.07 |
| Ablation: NO Leg Bio (Pos+Vel) | 76.40% | -9.32 |
| Ablation: Velocity ONLY | 57.14% | -28.57 |

- Clip length alone predicts the class in 46.6% of the clips (chance is 20%), so length is a potential shortcut. Removing it (velocity after resampling) did not lower the accuracy.
- The source prefix of the file name alone predicts the class in 76.4% of the clips. This was the first sign that the source matters, and it led to the split by source video in dataset v2.
- Velocity is the most important feature group (−16.15 points without it).

The audit was not repeated on the KF2 models.

![duration](chart1_duration_boxplots.png)
![ablation](chart2_ablation_and_counterfactuals.png)
![per class](chart3_per_class_f1_sensitivity.png)
