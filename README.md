# VisionDance

**Computer vision and deep learning system for ballet movement classification, real-time posture feedback, and choreographic synchronization using a standard camera.**

VisionDance is a B.Sc. Electrical Engineering final project (Afeka College of Engineering) designed to bridge the gap in independent dance practice outside the studio. Using only a standard webcam or smartphone camera—without wearable sensors or depth cameras—the system extracts a dancer's digital skeleton, classifies ballet movements, and provides objective technical feedback.

---

## System Overview

VisionDance operates in two complementary modes:

1. **Real-Time Technical Optimization:** Evaluates static positions and stabilization phases of the four target movements by computing joint angles and Center of Mass (CoM) relative to the base of support, delivering live color-coded visual feedback on the video overlay (target latency < 400ms).
2. **Choreographic Synchronization & Classification (Post-Processing):** Classifies performed ballet movements, aligns the dancer's motion sequence against a reference video using Dynamic Time Warping (DTW), generates a weighted performance score (50% rhythm, 30% spatial accuracy, 20% stability), and outputs a choreographic text log.

---

## Completed Module: Ballet Movement Classifier (MediaPipe + TCN)

The TCN movement classification model classifies a short clip into `balance`, `echappe`, `pirouette`, `sissonne` or `none` (another ballet step), from the dancer's skeleton only.

| TCN movement classification model ([KF7](experiments/KF7_tcn_movement_classification)) | Accuracy | Macro-F1 |
| :--- | :---: | :---: |
| Official test set (324 clips from 47 videos that were not in training) | **96.30%** (312/324) | 0.965 |
| 5-fold cross-validation, new videos (1,467 clips) | 94.75% | 0.948 |
| Cross-validation, choreographic works that were never in training ([KF6](experiments/KF6_hip_height), same features, 3 seeds) | 89.7% ± 1.0% | 0.899 |

The 95% range of the test accuracy is 92.7% – 98.8%.

| Class | Precision | Recall | F1 | Test clips |
| :--- | :---: | :---: | :---: | :---: |
| `balance` | 1.000 | 0.951 | 0.975 | 41 |
| `echappe` | 1.000 | 1.000 | 1.000 | 64 |
| `pirouette` | 0.912 | 1.000 | 0.954 | 73 |
| `sissonne` | 0.958 | 0.932 | 0.944 | 73 |
| `none` | 0.971 | 0.932 | 0.951 | 73 |

![TCN movement classification model: confusion matrix on the official test set](experiments/KF7_tcn_movement_classification/confusion_matrix_test.png)

### Dataset
* **Source:** [UJAnnChor](https://github.com/dvanderhaar/UJAnnChor) only (Margaux Bowditch and Dustin van der Haar, ICPR 2024; CC BY-NC-SA 4.0). Clips from YouTube and the AIST Dance Video Database, used in the first stages, are no longer part of the dataset.
* **Clips:** 1,791 clips from 244 videos of 21 choreographic works, up to 400 per class. The dataset's official split is used: 1,467 clips for training and 324 for testing.
* **Class `none`:** 7 other ballet steps from the same videos.
* **Why it was replaced:** in the previous dataset, the source of a clip almost gave away its class. Guessing the class from the choreographic work alone was right for 96% of the clips; now it is right for 62%. Details: [`data/`](data).

### Preprocessing
* **Pose:** 33 MediaPipe landmarks per frame, corrected for the aspect ratio of the video.
* **Normalization:** the skeleton is centered on the hip midpoint and scaled by the torso length. Velocities are per second and are computed *before* resampling to 31 frames, to preserve the physical speed.
* **Features (152 per frame):** positions and velocities of 22 body and 2 eye landmarks (144), leg symmetry and knee angles (6), hip height and its vertical velocity (2).
* **Hip height** shows the model a jump, which centering on the hips had hidden. *Tour en l'air* (a jump with a turn) is no longer mistaken for a pirouette: 51% → 97% classified correctly.
* **Augmentation (training only):** horizontal flip, mild Gaussian noise, scaling, and time masking.

### Model
* **Network:** Temporal Convolutional Network (Keras) – 3 residual blocks with dilations 1, 2, 4 (receptive field 29 of 31 frames), 16 filters, `LayerNormalization`, `SpatialDropout1D(0.35)`, `L2(0.005)`.
* **Training:** Adam, balanced class weights, early stopping on separate source videos that are not used for measuring.
* **Ensemble:** 5 models from 5-fold cross-validation, probabilities averaged (soft voting).
* **Size:** 7,509 parameters per model, 37,545 for the ensemble.
* **Files:** models, scalers and a loading example are in [`experiments/KF7_tcn_movement_classification/`](experiments/KF7_tcn_movement_classification).

### Development at a Glance

All 36 training sessions are documented in [`experiments/`](experiments).

| Stage | Main change | Dataset | Cross-validation accuracy | Test accuracy |
| :--- | :--- | :---: | :---: | :---: |
| R01 – R28 | Baseline, features and regularization, 4 series of 5 seeds | v1 | – | 70.14% → 82.36% ± 3.19% |
| [KF1](experiments/KF1_kfold_by_clip) | 5-fold cross-validation, split by clip | v1 | 95.50% ± 3.04% | 85.71% |
| [KF2](experiments/KF2_kfold_by_source_video) | Split by source video | v2 | 83.17% ± 6.15% | 93.46% |
| [KF3](experiments/KF3_aspect_fps_fix) | Aspect-ratio and frame-rate corrections, two identical runs | v2 | 82.21% and 84.05% | 92.16% and 92.81% |
| [KF4](experiments/KF4_seeds_separate_stopping) | Separate early-stopping videos, 5 seeds | v2 | 79.4% ± 1.8% | 90.6% ± 1.9% |
| [KF5](experiments/KF5_annchor_only) | UJAnnChor only | v3 | 91.41% | 92.90% |
| [KF6](experiments/KF6_hip_height) | Hip height, 3 seeds with and without | v3 | 91.0% → 94.8% | not used |
| **[KF7](experiments/KF7_tcn_movement_classification)** | **TCN movement classification model, with hip height** | v3 | **94.75%** | **96.30%** |

**How to read the table.** The test sets of v1, v2 and v3 are different, so results of different datasets cannot be compared directly. The KF1 cross-validation result is too optimistic: clips cut from the same source video were on both sides of the split. The ± is over the folds in KF1–KF2 and over the seeds in the other rows.

### Limitations
* The official test set was measured twice (KF5 and KF7). Hip height was chosen by cross-validation only.
* 13 of the 14 works in the test set also appear in training, in other videos. For works that were never seen, the 89.7% above is the better estimate.
* `none` does not include walking, standing or transitions between steps.
* All clips are stage performances, 0.5–2.1 seconds long and already cut around the step. The model has not been tested on webcam or phone videos.
* Four of the 12 test errors are probably a labelling error in the dataset ([details](experiments/KF7_tcn_movement_classification)). The reported result was not changed.

---

## Repository Structure

```
notebooks/     dataset and training notebooks, with outputs
experiments/   one folder per run: results, figures, explanation; KF7 is the current
               TCN movement classification model
data/          the three dataset versions: clip tables and description (no videos)
scripts/       creation of dataset v2, and the annotation table of dataset v3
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
- [x] Dataset from UJAnnChor only, with its official train / test split
- [x] TCN movement classification model with hip-height features (96.30% on the official test set)
- [ ] CPU inference latency profiling on target laptop hardware
- [ ] Real-time technical optimization engine (joint angles, CoM, Live UI overlay)
- [ ] Choreographic synchronization engine (FastDTW, weighted scoring, Summary Dashboard)
- [ ] End-to-end integration and validation testing

---

## Author & Supervision

* **Author:** Shoval Shemesh Srugo — B.Sc. Electrical Engineering (Signal Processing & Computers), Afeka College of Engineering
* **Project Advisor:** Roman Frenkel

Claude (Anthropic) assisted in identifying the source videos for dataset v2, writing and adapting the notebooks from KF2 onwards (including dataset v3 and KF7), analysing the results, and organizing this repository.
