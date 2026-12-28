# Notebooks

Written for Google Colab with Google Drive; the paths in `Config` point to the project folder on Drive. Run the cells from top to bottom. Each notebook keeps the output of its last run.

| Notebook | Runs | Main change |
|:--|:--|:--|
| `train_tcn_1` | R04 (R01–R03 were earlier versions) | baseline model |
| `train_tcn_2` | R05 | velocity before resampling, flip augmentation, stronger regularization |
| `train_tcn_3` | R06, R09–R13 | 6 leg features; 5 seeds |
| `train_tcn_4` | R08 | dropout 0.30 |
| `train_tcn_5` | R14–R18 | series A: extended dataset |
| `train_tcn_6` | R19–R23 | series B: no face landmarks |
| `train_tcn_7` | R24–R28 | series C: two eye landmarks |
| `train_tcn_8_k_folds` | KF1 | 5 folds by clip |
| `train_tcn_9_k_folds_new_dataset` | KF2 | 5 folds by source video, dataset v2 |
| `train_tcn_10_aspect_fps` | KF3, KF4 | aspect-ratio and frame-rate corrections; 5 seeds with separate early-stopping videos |
| `build_annchor_pose` | dataset v3 | skeletons of all UJAnnChor videos in one file (run once, before 11–13) |
| `train_tcn_11` | KF5 | UJAnnChor only |
| `train_tcn_12_hip` | KF6 | hip height, with and without, 3 seeds |
| **`train_tcn_13_final`** | **KF7** | **TCN movement classification model** |
| `confounder_shortcut_audit` | confounder audit | tests KF1 for shortcuts |
