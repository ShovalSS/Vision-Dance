# VisionDance

**Computer vision and deep learning system for ballet movement classification, real-time posture feedback, and choreographic synchronization using a standard camera.**

VisionDance is a B.Sc. Electrical Engineering final project (Afeka College of Engineering) designed to bridge the gap in independent dance practice outside the studio. Using only a standard webcam or smartphone camera—without wearable sensors or depth cameras—the system extracts a dancer's digital skeleton, classifies ballet movements, and provides objective technical feedback.

---

## System Overview

VisionDance operates in two complementary modes:

1. **Real-Time Technical Optimization:** Evaluates static foundational movements (e.g., *Plié*, *Relevé*) by computing joint angles and Center of Mass (CoM) relative to the base of support, delivering live color-coded visual feedback on the video overlay (target latency < 400ms).
2. **Choreographic Synchronization & Classification (Post-Processing):** Classifies performed ballet movements, aligns the dancer's motion sequence against a reference video using Dynamic Time Warping (DTW), generates a weighted performance score (50% rhythm, 30% spatial accuracy, 20% stability), and outputs a choreographic text log.

---

## Completed Module: Ballet Movement Classifier (MediaPipe + 5-Fold TCN)

The core movement classification pipeline has been developed, trained, and validated on a strictly isolated test set.

### Dataset & Preprocessing
* **Dataset:** 894 curated ballet video clips (0.5–2 seconds, minimum 14 frames) across 5 classes: `balance`, `echappe`, `pirouette`, `sissonne`, and `none` (background/transition movements).
* **Strict Data Split (Zero Leakage):** 567 Train / 166 Validation / 161 locked Test clips.
* **Spatial & Temporal Normalization:** Skeletons are centered around the hip midpoint and scaled by torso length. Joint velocities are computed *before* temporal resampling to 31 frames to preserve physical speed (critical for separating fast turns from static poses).
* **Feature Engineering (150 Features):** 22 core body landmarks (positions & velocities), 2 eye landmarks (preserving head *spotting* for pirouettes while removing noisy facial landmarks), and 6 biomechanical leg-symmetry and knee-angle features to distinguish `echappe` from `sissonne`.
* **Augmentation:** Horizontal skeleton flipping (applied exclusively to training folds), mild Gaussian noise, and temporal masking.

### Model Architecture
* **Network:** Lightweight Temporal Convolutional Network (TCN) built in Keras—3 residual blocks with dilated 1D convolutions (dilation factors 1, 2, 4; receptive field of 29/31 frames), `LayerNormalization`, `SpatialDropout1D(0.35)`, and `L2(0.005)` regularization with 16 filters.
* **Ensemble:** Stratified 5-Fold Cross-Validation (`Train + Val` combined, 733 clips) with Soft-Voting probability averaging.
* **Efficiency:** 7,477 parameters per model (~200 KB) — **37,385 parameters total (~1 MB)** for the full 5-fold ensemble, designed for fast CPU inference on a standard laptop.

### Results (Locked Test Set — 161 Clips)

| Metric / Class | Single Model (5-Seed Avg) | 5-Fold TCN Ensemble | Precision / Recall (Ensemble) |
| :--- | :---: | :---: | :---: |
| **Test Accuracy** | 82.36% ± 3.19% | **85.71%** | — |
| **Test Macro-F1** | 0.827 ± 0.032 | **0.860** | 0.873 / 0.858 |
| `sissonne` (F1) | 0.917 | 0.912 | 86.1% / 96.9% |
| `none` (F1) | 0.899 | 0.900 | 96.4% / 84.4% |
| `echappe` (F1) | 0.763 | 0.889 | 90.3% / 87.5% |
| `pirouette` (F1) | 0.823 | 0.847 | 96.2% / 75.8% |
| `balance` (F1) | 0.731 | 0.750 | 67.5% / 84.4% |

---

## Tech Stack

* **Language:** Python
* **Computer Vision & Pose Estimation:** MediaPipe Pose, OpenCV
* **Deep Learning:** TensorFlow / Keras
* **Data Processing & Analysis:** NumPy, SciPy, scikit-learn

---

## Roadmap

- [x] MediaPipe 33-landmark extraction and hip/torso normalization pipeline
- [x] Ballet dataset curation and 5-class movement classifier (5-Fold TCN Ensemble, 85.71% accuracy)
- [ ] CPU inference latency profiling on target laptop hardware
- [ ] Real-time technical optimization engine (joint angles, CoM, Live UI overlay)
- [ ] Choreographic synchronization engine (FastDTW, weighted scoring, Summary Dashboard)
- [ ] End-to-end integration and validation testing

---

## Author & Supervision

* **Author:** Shoval Shemesh Srugo — B.Sc. Electrical Engineering (Signal Processing & Computers), Afeka College of Engineering
* **Project Advisor:** Roman Frenkel
