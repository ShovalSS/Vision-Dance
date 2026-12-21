# Datasets

Both versions contain **the same 913 short ballet clips** in 5 classes: `balance`, `echappe`, `pirouette`, `sissonne` and `none` (other movements and transitions). 19 clips are skipped in training because they are shorter than 14 frames or no pose was detected, which leaves **894 valid clips**. Only the division into train / validation / test differs.

The videos themselves are **not in this repository**: they come from third-party sources and show identifiable people, and each zip (about 268 MB) is above GitHub's 100 MB file limit. The tables here list every clip and its split.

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

Every clip was assigned to a source video (199 in total), and every source video is in **one split only**. Used in KF2. File: [`dataset_split_by_video.csv`](v2_split_by_video/dataset_split_by_video.csv)

| Column | Meaning |
|:--|:--|
| `video_id` | path of the clip in v1 |
| `source_video` | the source video the clip was cut from |
| `old_split`, `new_split` | the split in v1 and in v2 |
| `n_frames` | clip length in frames |
| `used_in_training` | `False` for the 19 skipped clips |

The source videos were identified visually (background, costume, captions), with the help of Claude (Anthropic), because the clip names do not always show the source. An undetected match is still possible. v2 is created from v1 by [`scripts/build_dataset_v2.py`](../scripts/build_dataset_v2.py).

The split is by source video, not by dancer: the same dancer may appear in more than one source video.
