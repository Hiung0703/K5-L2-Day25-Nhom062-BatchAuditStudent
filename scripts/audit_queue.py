"""Build a small, deduplicated CVAT review queue from flags.csv.

Example:
    python scripts/audit_queue.py ket-qua/flags.csv data --out local/audit_queue.csv --per-lot 3

The output is a review queue only. It never marks a box as opened or makes a
visual decision for the reviewer.
"""

import argparse
import csv
import json
from collections import defaultdict
from pathlib import Path


PRIORITY = {"E3": 90, "E2": 80, "E1": 75, "E7": 70, "E4": 65, "E5": 60, "E6": 50, "E8": 40}


def read_flags(path):
    grouped = defaultdict(lambda: {"codes": set(), "rules": set(), "class": ""})
    with Path(path).open(newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            key = (row["lot"], row["frame"], row["box_id"])
            item = grouped[key]
            item["class"] = row["class"]
            item["codes"].add(row["code"])
            item["rules"].add(row["rule"])
    return grouped


def pp_id_for(data_dir, lot, frame, box_id):
    path = Path(data_dir) / lot / "prelabel.json"
    doc = json.loads(path.read_text(encoding="utf-8"))
    number = int(box_id[1:])
    box = doc["frames"][frame][number - 1]
    return str(box.get("pp_id") or "")


def build_queue(flags, data_dir, per_lot):
    rows = []
    for (lot, frame, box_id), item in flags.items():
        codes = sorted(item["codes"], key=lambda code: (-PRIORITY.get(code, 0), code))
        if item["class"] in {"Cyclist", "Pedestrian"}:
            note = (
                "Nhận xét nhóm: box có khả năng là bụi cây/thảm thực vật bị nhận nhầm "
                f"thành {item['class']}; cần xác minh bằng point cloud và camera."
            )
        elif item["class"] == "Car":
            note = (
                "Nhận xét nhóm: nhiều box Car có khả năng là box thừa hoặc nhận nhầm xe; "
                "cần xác minh có xe thật và box có bao đúng xe không."
            )
        else:
            note = "Cần xác minh box và class bằng point cloud/camera trong CVAT."
        rows.append({
            "lot": lot,
            "frame": frame,
            "box_id": box_id,
            "class": item["class"],
            "pp_id": pp_id_for(data_dir, lot, frame, box_id),
            "codes": "+".join(codes),
            "rules": "+".join(sorted(item["rules"])),
            "priority": max(PRIORITY.get(code, 0) for code in codes),
            "note_suggestion": note,
        })

    selected = []
    for lot in sorted({row["lot"] for row in rows}):
        candidates = sorted(
            (row for row in rows if row["lot"] == lot),
            key=lambda row: (-row["priority"], row["frame"], int(row["box_id"][1:])),
        )
        chosen = []
        used_frames = set()
        for row in candidates:
            if row["frame"] not in used_frames or len(chosen) >= per_lot:
                chosen.append(row)
                used_frames.add(row["frame"])
            if len(chosen) == per_lot:
                break
        selected.extend(chosen)
    return selected


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("flags", type=Path)
    parser.add_argument("data", type=Path)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--per-lot", type=int, default=3)
    args = parser.parse_args()
    if args.per_lot < 1:
        parser.error("--per-lot phải >= 1")
    rows = build_queue(read_flags(args.flags), args.data, args.per_lot)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    fields = ("lot", "frame", "box_id", "class", "pp_id", "codes", "rules", "priority", "note_suggestion")
    with args.out.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    print(f"Đã chọn {len(rows)} box ({args.per_lot}/lô) -> {args.out}")


if __name__ == "__main__":
    main()
