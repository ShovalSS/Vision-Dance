# =====================================================================
# Builds dataset_v2.zip: same clips, new train/val/test folders in which every
# source video appears in ONE split only. The original dataset.zip is not changed.
# Upload dataset_split_by_video.csv to the TCN_model folder on Drive, then run once.
# =====================================================================
import os, shutil, zipfile
import pandas as pd

BASE  = "/content/drive/MyDrive/Colab Notebooks/final project/TCN_model"
CACHE = f"{BASE}/cache/keypoints_tasks_full_fpsnative"
SRC, DST = "/content/data_original", "/content/data_v2"

table = pd.read_csv(f"{BASE}/dataset_split_by_video.csv")
assert table.groupby("source_video").new_split.nunique().max() == 1

shutil.rmtree(SRC, ignore_errors=True); shutil.rmtree(DST, ignore_errors=True)
with zipfile.ZipFile(f"{BASE}/dataset.zip") as z:
    z.extractall(SRC)

found = {}
for dp, _, files in os.walk(SRC):
    if "__MACOSX" in dp: continue
    for f in files:
        if f.startswith("._"): continue
        split, cls = dp.split(os.sep)[-2:]
        found[f"{split}/{cls}/{os.path.splitext(f)[0]}"] = os.path.join(dp, f)

missing = [v for v in table.video_id if v not in found]
assert not missing, f"{len(missing)} clips from the table are not in the zip, e.g. {missing[:3]}"
extra = set(found) - set(table.video_id)
if extra: print(f"[WARN] {len(extra)} files are not in the table and are left out, e.g. {sorted(extra)[:3]}")

copied = 0
for r in table.itertuples():
    folder = f"{DST}/{r.new_split}/{r.video_id.split('/')[1]}"
    os.makedirs(folder, exist_ok=True)
    shutil.copy2(found[r.video_id], folder)
    # reuse the keypoints that were already extracted (adds files, never overwrites)
    old_kp = f"{CACHE}/{r.video_id}.npy"
    new_kp = f"{CACHE}/{r.new_split}/{r.video_id.split('/')[1]}/{r.clip}.npy"
    if os.path.exists(old_kp) and not os.path.exists(new_kp):
        os.makedirs(os.path.dirname(new_kp), exist_ok=True)
        shutil.copy2(old_kp, new_kp); copied += 1

shutil.make_archive("/content/dataset_v2", "zip", DST)
shutil.copy2("/content/dataset_v2.zip", f"{BASE}/dataset_v2.zip")
print(pd.crosstab(table["class"], table.new_split, margins=True))
print(f"keypoint files copied: {copied}\nSaved: {BASE}/dataset_v2.zip")
