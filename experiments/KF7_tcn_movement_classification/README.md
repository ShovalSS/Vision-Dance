# KF7 – TCN movement classification model

Session folder `final_model` · notebook `train_tcn_13_final` · dataset v3

**This is the current version of the TCN movement classification model.** The other modules of VisionDance are still in development. It is the KF6 model with hip height (152 features), trained on the UJAnnChor training clips and measured on the official test set.

| | Cross-validation (1,467 clips) | Official test, ensemble (324 clips) |
|:--|:--:|:--:|
| Accuracy | **94.75%** | **96.30%** (312/324) |
| Macro-F1 | 0.948 | 0.965 |
| F1 `balance` | 0.950 | 0.975 |
| F1 `echappe` | 0.953 | 1.000 |
| F1 `pirouette` | 0.957 | 0.954 |
| F1 `sissonne` | 0.966 | 0.944 |
| F1 `none` | 0.913 | 0.951 |

95% range of the test accuracy: 92.7% – 98.8% (bootstrap over the 47 test videos).

| Model | Measured accuracy | Best epoch / run | Stop-set loss |
|:--:|:--:|:--:|:--:|
| 1 | 95.7% | 122 / 137 | 0.170 |
| 2 | 92.6% | 121 / 136 | 0.244 |
| 3 | 95.2% | 132 / 147 | 0.222 |
| 4 | 95.4% | 85 / 100 | 0.192 |
| 5 | 94.9% | 149 / 150 | 0.194 |

## Configuration

| | |
|:--|:--|
| Input | 31 frames × 152 features |
| Features | 72 positions + 72 velocities per second (22 body and 2 eye landmarks), 6 leg-symmetry and knee-angle features, 2 hip-height features |
| Network | 3 residual TCN blocks, kernel 3, dilations 1-2-4 (receptive field 29 frames), 16 filters, dropout 0.35, L2 0.005 |
| Size | 7,509 parameters per model, 37,545 for the 5-model ensemble |
| Training | Adam, learning rate 0.001, batch 32, up to 150 epochs, early stopping (patience 15) on separate videos, seed 42 |
| Augmentation | horizontal flip, noise, scaling, time masking |
| Decision | mean of the 5 models' probabilities (soft voting) |

## Using the model

`models/` holds the 5 networks and their scalers. The features must be calculated with `pose_features` from the notebook (it needs the raw MediaPipe landmarks, the aspect ratio and the frame rate of the video).

```python
import numpy as np
from tensorflow import keras

CLASSES = ["balance", "echappe", "pirouette", "sissonne", "none"]
folds = [(keras.models.load_model(f"models/fold{i}_best_model.keras"),
          np.load(f"models/fold{i}_scaler.npz")) for i in range(1, 6)]

def predict(features):                      # features: (31, 152), from pose_features(...)
    probs = [m.predict(((features - s["mean"]) / s["scale"])[None].astype("float32"), verbose=0)[0]
             for m, s in folds]
    p = np.mean(probs, axis=0)
    return CLASSES[p.argmax()], float(p.max())
```

## The 12 errors on the official test

| Video | Start (s) | Step in UJAnnChor | Class | Predicted | Confidence |
|:--|:--:|:--|:--:|:--:|:--:|
| AUR0042 | 34.06 | SissonneF | `sissonne` | `none` | 61% |
| BRO0026 | 24.35 | Balance | `balance` | `none` | 67% |
| FRA0018 | 5.84 | GrandJete | `none` | `sissonne` | 53% |
| HAF0022 | 4.37 | ExtDerriere | `none` | `sissonne` | 75% |
| HAF0022 | 88.53 | SissonneF | `sissonne` | `pirouette` | 85% |
| HAF0022 | 89.35 | SissonneF | `sissonne` | `pirouette` | 85% |
| HAF0022 | 90.35 | SissonneF | `sissonne` | `pirouette` | 92% |
| HAF0022 | 91.35 | SissonneF | `sissonne` | `pirouette` | 98% |
| KIT0033 | 45.01 | Balance | `balance` | `sissonne` | 34% |
| LUC0023 | 15.00 | ExtensionSecond | `none` | `pirouette` | 80% |
| PAR0017 | 12.04 | Courus | `none` | `pirouette` | 50% |
| PAR0018 | 9.73 | Courus | `none` | `pirouette` | 47% |

Four of the errors are consecutive clips of one video (HAF0022, 88.5–92.2 s), labelled *sissonne* and classified as *pirouette* with 85–98% confidence. In the two clips we looked at, the dancer turns on one leg without a jump, so this is probably a labelling error in the dataset. The official result was **not** changed.

When the confidence is 0.9 or more (85.5% of the test clips), 99.3% of the predictions are correct.

## Limitations

* The official test set was measured twice: in KF5 (92.90%) and here. The hip-height feature was chosen by cross-validation only, but this is still the second measurement on the same test set.
* 13 of the 14 works in the test set also appear in training, in other videos. For a work that was never seen, the KF6 estimate is lower: 89.7%.
* The class `none` holds 7 other ballet steps. It does not include walking, standing or transitions between steps.
* All clips are stage performances, 0.5–2.1 seconds long, already cut around the step. The model was not tested on webcam or phone videos, or on a continuous video.
* The running time has not been measured yet.

![learning curves](learning_curves_5_folds.png)
![cross-validation confusion matrix](confusion_matrix_oof.png)
![test confusion matrix](confusion_matrix_test.png)
