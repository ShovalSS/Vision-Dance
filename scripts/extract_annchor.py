"""Build one clean annotation table from the UJAnnChor CSV files.

Usage:
    python extract_annchor.py CSV_FOLDER AnnChor1000-TD.json annchor_annotations.csv

CSV_FOLDER            "Annotation Files/CSV Original Annotation Files"
AnnChor1000-TD.json   used only for the official training/testing split
"""
import csv
import json
import re
import sys
from collections import Counter
from pathlib import Path

# Same class order as label_id in AnnChor1000-TD.json (WaltzStep is named Balance here)
CLASSES = ["ExtDerriere", "Courus", "EchappeSecond", "CabrioleDevant", "GrandJete",
           "Pirouette", "SissonneF", "ExtensionSecond", "TourEnLair",
           "CabrioleDerriere", "Balance"]

# BalletSteps code -> (class, side)
CODES = {
    0: ("ExtDerriere", "right"), 1: ("ExtDerriere", "left"),
    2: ("Courus", ""), 3: ("EchappeSecond", ""),
    4: ("CabrioleDevant", "right"), 5: ("CabrioleDevant", "left"),
    6: ("GrandJete", "right"), 7: ("GrandJete", "left"),
    8: ("Pirouette", "right"), 9: ("Pirouette", "left"),
    10: ("SissonneF", "right"), 11: ("SissonneF", "left"),
    12: ("ExtensionSecond", "right"), 13: ("ExtensionSecond", "left"),
    14: ("TourEnLair", ""),
    15: ("CabrioleDerriere", "right"), 16: ("CabrioleDerriere", "left"),
    17: ("Balance", "right"), 18: ("Balance", "left"),
}
BACKWARDS = 19  # marks "dancer faces away", not a ballet step


def read_rows(path):
    """Yield parsed rows, including files where each line is wrapped in extra quotes."""
    with open(path, encoding="utf-8-sig") as f:
        for line in f:
            if not line.strip() or line.lstrip('"').startswith("#"):
                continue
            row = next(csv.reader([line]))
            while len(row) > 1 and row[-1] == "":
                row.pop()
            if len(row) == 1:  # AUR, BRO, LUC, LA3
                row = next(csv.reader([row[0]]))
            yield row


def main(csv_folder, split_json, out_path):
    database = json.loads(Path(split_json).read_text(encoding="utf-8"))["database"]
    files = sorted(Path(csv_folder).glob("*.csv"))
    if not files:
        sys.exit(f"No CSV files found in {csv_folder}")

    rows, skipped = [], Counter()
    for path in files:
        for _, file_list, start, end, metadata in read_rows(path):
            meta = json.loads(metadata)
            if "BalletSteps" not in meta:  # OnlyOneDancer? flag
                continue
            code = int(meta["BalletSteps"])
            if code == BACKWARDS:
                skipped["backwards"] += 1
                continue
            if not start or not end:
                skipped["missing time"] += 1
                continue
            start, end = float(start), float(end)
            if end <= start:
                skipped["zero length"] += 1
                continue
            video = re.search(r"([A-Za-z0-9]+)\.mp4", file_list).group(1)
            label, side = CODES[code]
            rows.append((video, database[video]["subset"], start, end,
                         label, CLASSES.index(label), side))

    rows.sort(key=lambda r: (r[0], r[2], r[3]))
    with open(out_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["video_id", "subset", "start", "end", "label", "label_id", "side"])
        writer.writerows(rows)

    print(f"{len(files)} files, {len({r[0] for r in rows})} videos, {len(rows)} annotations")
    print("Skipped:", dict(skipped))
    for subset in ("training", "testing"):
        counts = Counter(r[4] for r in rows if r[1] == subset)
        print(subset, sum(counts.values()), {c: counts[c] for c in CLASSES})


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    main(*sys.argv[1:])
