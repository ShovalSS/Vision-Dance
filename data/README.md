# Datasets

Three versions were used during the project. The current TCN movement classification model (KF7) uses **v3**.

| Version | Source | Clips | Split | Runs |
|:--|:--|:--:|:--|:--|
| v1 | UJAnnChor, YouTube, AIST Dance Video Database | 894 | by clip | R01–R28, KF1 |
| v2 | the same clips as v1 | 894 | by source video | KF2–KF4 |
| **v3** | **UJAnnChor only** | 1,791 | the dataset's official split | KF5–KF7 |

The videos themselves are **not in this repository**: they come from third-party sources and show identifiable people. The tables here list every clip and its split.

## v1 and v2

Both versions contain **the same 913 short ballet clips** in 5 classes: `balance`, `echappe`, `pirouette`, `sissonne` and `none` (other movements and transitions). 19 clips are skipped in training because they are shorter than 14 frames or no pose was detected, which leaves **894 valid clips**. Only the division into train / validation / test differs.

## v1 – split by clip (`dataset.zip`)

| Split | `balance` | `echappe` | `pirouette` | `sissonne` | `none` | Total |
|:--|:--:|:--:|:--:|:--:|:--:|:--:|
| train | 100 | 114 | 98 | 102 | 153 | 567 |
| val | 34 | 37 | 24 | 34 | 37 | 166 |
| test | 32 | 32 | 33 | 32 | 32 | 161 |
| **Total** | 166 | 183 | 155 | 168 | 222 | 894 |

Used in runs R14–R28, KF1 and the confounder audit. File: [`split_manifest.csv`](v1_split_by_clip/split_manifest.csv)

The zip grew during development:

| Runs | Valid clips (train / val / test) | Reason |
|:--|:--:|:--|
| R01 | 535 / 149 / 144 | `min_frames=20` discards short clips |
| R02 | 546 / 163 / 152 | `min_frames=14` |
| R03–R13 | 553 / 163 / 152 | dataset clean-up |
| R14–R28, KF1 | 567 / 166 / 161 | extended: +14 échappé clips in train, +3 clips in val, +9 pirouette clips in test |

**Problem found later:** 47 of the 161 test clips (29%), including all 32 `sissonne` test clips, were cut from a source video that also gave clips of the same class to train / validation.

## v2 – split by source video (`dataset_v2.zip`)

| Split | `balance` | `echappe` | `pirouette` | `sissonne` | `none` | Total | Source videos |
|:--|:--:|:--:|:--:|:--:|:--:|:--:|:--:|
| train | 109 | 114 | 104 | 111 | 138 | 576 | 127 |
| val | 31 | 33 | 27 | 28 | 46 | 165 | 37 |
| test | 26 | 36 | 24 | 29 | 38 | 153 | 35 |
| **Total** | 166 | 183 | 155 | 168 | 222 | 894 | 199 |

Every clip was assigned to a source video (199 in total), and every source video is in **one split only**. Used in KF2, KF3 and KF4. File: [`dataset_split_by_video.csv`](v2_split_by_video/dataset_split_by_video.csv)

| Column | Meaning |
|:--|:--|
| `video_id` | path of the clip in v1 |
| `source_video` | the source video the clip was cut from |
| `old_split`, `new_split` | the split in v1 and in v2 |
| `n_frames` | clip length in frames |
| `used_in_training` | `False` for the 19 skipped clips |

The source videos were identified visually (background, costume, captions), with the help of Claude (Anthropic), because the clip names do not always show the source. An undetected match is still possible. v2 is created from v1 by [`scripts/build_dataset_v2.py`](../scripts/build_dataset_v2.py).

The split is by source video, not by dancer: the same dancer may appear in more than one source video.

## v3 – UJAnnChor only

| Split | `balance` | `echappe` | `pirouette` | `sissonne` | `none` | Total | Source videos |
|:--|:--:|:--:|:--:|:--:|:--:|:--:|:--:|
| train | 184 | 302 | 327 | 327 | 327 | 1,467 | 197 |
| test | 41 | 64 | 73 | 73 | 73 | 324 | 47 |
| **Total** | 225 | 366 | 400 | 400 | 400 | 1,791 | 244 |

Used in KF5, KF6 and KF7. File: [`selected_clips.csv`](v3_annchor_only/selected_clips.csv)

**Why the dataset was replaced.** In v1 and v2 all the `none` clips came from web videos (mostly YouTube) and the AIST Dance Video Database, while almost all the target steps came from stage performances in UJAnnChor. The source of a clip therefore almost gave away its class: guessing the class from the choreographic work alone was right for 96% of the clips. In v3 `none` and `pirouette` are taken from the same videos as the other steps, and this guess is right for 62%. UJAnnChor also has an official train / test split, one source to cite and a clear licence.

**How the clips were chosen**

1. MediaPipe Pose was run once on all 1,020 UJAnnChor videos, and all the skeletons were saved in one file (`annchor_pose.h5`, 830 MB, not in this repository). See [`build_annchor_pose`](../notebooks/build_annchor_pose.ipynb).
2. Only the 245 videos that contain a balancé, an échappé or a sissonne are used, so that `pirouette` and `none` come from the same videos as the rarer steps.
3. Only clips of 0.5–2.1 seconds, with a skeleton in at least 80% of the frames. One video has no clip left after this step.
4. At most 400 clips per class, so that `pirouette` and `none` are not much larger than the rest.
5. The official split of UJAnnChor is kept. A source video is in one split only.

**What remains.** Works and classes are still partly connected: échappé appears in only 4 works, and 390 of the 400 sissonne clips come from 3 works (AUR, PHD and TCM). This is why the results are also measured on works that were not in training.

`none` holds 7 other steps: *extension derrière* (65), *courus* (64), *extension à la seconde* (64), *grand jeté* (64), *cabriole derrière* (63), *tour en l'air* (63) and *cabriole devant* (17). Right and left versions of a step are merged. The step called *waltz step* in UJAnnChor is called `balance` here.

| Column | Meaning |
|:--|:--|
| `source_video`, `work` | the UJAnnChor video, and the choreographic work it belongs to |
| `label`, `target` | the step in UJAnnChor, and the class in this project |
| `start`, `end`, `seconds` | position in the video, in seconds |
| `subset` | official split |
| `pose_found` | share of frames in which a skeleton was found |

The annotation table is created from the UJAnnChor files by [`scripts/extract_annchor.py`](../scripts/extract_annchor.py). Four of its CSV files have another quoting style and need special handling.

**Credit and licence.** AnnChor / UJAnnChor by Margaux Bowditch and Dustin van der Haar, ICPR 2024: <https://github.com/dvanderhaar/UJAnnChor>, licence CC BY-NC-SA 4.0. `selected_clips.csv` is derived from its annotations and is shared under the same licence.
