# VisionDance

**Computer vision and deep learning system for ballet movement classification, real-time posture feedback, and choreographic synchronization using a standard camera.**

VisionDance is a B.Sc. Electrical Engineering final project (Afeka College of Engineering) designed to bridge the gap in independent dance practice outside the studio. Using only a standard webcam or smartphone camera—without wearable sensors or depth cameras—the system extracts a dancer's digital skeleton, classifies ballet movements, and provides objective technical feedback.

---

## System Overview

VisionDance operates in two complementary modes:

1. **Real-Time Technical Optimization:** Evaluates static positions and stabilization phases of the four target movements by computing joint angles and Center of Mass (CoM) relative to the base of support, delivering live color-coded visual feedback on the video overlay (target latency < 400ms).
2. **Choreographic Synchronization & Classification (Post-Processing):** Classifies performed ballet movements, aligns the dancer's motion sequence against a reference video using Dynamic Time Warping (DTW), generates a weighted performance score (50% rhythm, 30% spatial accuracy, 20% stability), and outputs a choreographic text log.

---

## Completed Module: Ballet Movement Classifier (MediaPipe + 5-Fold TCN)

The movement classification module has been developed and evaluated in two stages. All 30 training sessions are documented in [`experiments/`](experiments).

| Stage | Split | Cross-validation accuracy | Test accuracy (ensemble) |
| :--- | :--- | :---: | :---: |
| 1 – [KF1](experiments/KF1_kfold_by_clip) | by clip (dataset v1) | 95.50% ± 3.04% | 85.71% (138/161) |
| 2 – [KF2](experiments/KF2_kfold_by_source_video) | **by source video** (dataset v2) | **83.17% ± 6.15%** | **93.46%** (143/153) |

**Why two stages.** After stage 1 we found that clips cut from the same source video appeared on both sides of the split, so the stage 1 cross-validation result is too optimistic. In stage 2 the same clips were divided again so that every source video is in one split only, and the same model was retrained. The two test sets are different, so their results cannot be compared directly. The stage 2 cross-validation result is the more careful estimate for new videos.

### Dataset & Preprocessing
* **Dataset:** 894 valid ballet clips (minimum 14 frames) in 5 classes: `balance`, `echappe`, `pirouette`, `sissonne`, and `none` (other movements and transitions). Both versions are described in [`data/`](data).
* **Normalization:** Skeletons are centered on the hip midpoint and scaled by torso length. Velocities are computed *before* resampling to 31 frames, to preserve the physical speed.
* **Features (150 per frame):** positions and velocities of 22 body landmarks and 2 eye landmarks (head *spotting* in the pirouette), and 6 leg-symmetry and knee-angle features.
* **Augmentation (training only):** horizontal flip, mild Gaussian noise, scaling, and time masking.

### Model
* **Network:** Temporal Convolutional Network (Keras) – 3 residual blocks with dilations 1, 2, 4 (receptive field 29 of 31 frames), 16 filters, `LayerNormalization`, `SpatialDropout1D(0.35)`, `L2(0.005)`.
* **Ensemble:** 5 models from 5-fold cross-validation, probabilities averaged (soft voting).
* **Size:** 7,477 parameters per model, 37,385 for the ensemble.

### Development at a Glance

| Step | Main change | Test accuracy (dataset v1) |
| :--- | :--- | :---: |
| R01 | Baseline | 70.14% |
| R05 | Velocity before resampling, flip augmentation, stronger regularization | 81.58% |
| R06 | 6 leg-symmetry and knee-angle features | 85.53% |
| Series A | Extended dataset, 5 seeds | 81.24% ± 5.00% |
| Series B | Face landmarks removed, 5 seeds | 80.87% ± 3.27% |
| Series C | Two eye landmarks returned, 5 seeds (chosen) | 82.36% ± 3.19% |

R01 was tested on 144 clips, R05–R06 on 152, and the series on 161. Full list and parameters: [`experiments/README.md`](experiments/README.md).

---

## Repository Structure

```
notebooks/     training notebooks 1–9 and the confounder audit, with outputs
experiments/   one folder per run: parameters, curves, confusion matrix, explanation
data/          the two dataset versions: split tables and description (no videos)
scripts/       creation of dataset v2 from v1
```

---

## Tech Stack

* **Language:** Python
* **Computer Vision & Pose Estimation:** MediaPipe Pose, OpenCV
* **Deep Learning:** TensorFlow / Keras
* **Data Processing & Analysis:** NumPy, SciPy, scikit-learn

---

## Roadmap

- [x] MediaPipe 33-landmark extraction and hip/torso normalization pipeline
- [x] Ballet dataset curation and 5-class movement classifier (5-Fold TCN Ensemble)
- [x] Re-split by source video and retraining (83.17% ± 6.15% cross-validation accuracy)
- [ ] CPU inference latency profiling on target laptop hardware
- [ ] Real-time technical optimization engine (joint angles, CoM, Live UI overlay)
- [ ] Choreographic synchronization engine (FastDTW, weighted scoring, Summary Dashboard)
- [ ] End-to-end integration and validation testing

---

## Author & Supervision

* **Author:** Shoval Shemesh Srugo — B.Sc. Electrical Engineering (Signal Processing & Computers), Afeka College of Engineering
* **Project Advisor:** Roman Frenkel

Claude (Anthropic) assisted in identifying the source videos for dataset v2, adapting the notebook for the split by source video, and organizing this repository.
