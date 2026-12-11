"""Validate a completed T6 QC file without changing it.

Usage:
    python scripts/check_qc.py data --fixed ket-qua --qc ket-qua/qc.csv

The script checks identities, hashes, duplicates, reviewer fields, error codes,
minimum 60 reviewed boxes and minimum 8 reviewed boxes per lot. It never fills
missing reviews automatically.
"""

import argparse
import csv
from collections import Counter
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from labkit.qc_contract import (  # noqa: E402
    FIELDS,
    LOTS,
    MIN_QC_PER_LOT,
    MIN_QC_TOTAL,
    population,
    valid_reviews,
)


def lot_files(data: Path, fixed: Path | None):
    return {
        lot: (fixed / f"{lot}_fixed.json"
              if fixed and (fixed / f"{lot}_fixed.json").is_file()
              else data / lot / "prelabel.json")
        for lot in LOTS
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("data", type=Path)
    parser.add_argument("--qc", type=Path, default=Path("ket-qua/qc.csv"))
    parser.add_argument("--fixed", type=Path)
    args = parser.parse_args()

    files = lot_files(args.data, args.fixed)
    expected = set(population(files))
    with args.qc.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        missing_columns = [field for field in FIELDS if field not in (reader.fieldnames or [])]
        if missing_columns:
            print("Thiếu cột: " + ", ".join(missing_columns))
            return 2
        rows = list(reader)

    valid = valid_reviews(rows, expected)
    counts = Counter(row.get("lot", "") for row in valid)
    print(f"QC hợp lệ: {len(valid)}/{MIN_QC_TOTAL} box")
    for lot in LOTS:
        print(f"{lot}: {counts[lot]}/{MIN_QC_PER_LOT}")

    problems = []
    if len(valid) != len(rows):
        problems.append(f"{len(rows) - len(valid)} dòng thiếu review, sai ID/hash, trùng hoặc sai mã")
    if len(valid) < MIN_QC_TOTAL:
        problems.append(f"cần ít nhất {MIN_QC_TOTAL} box hợp lệ")
    for lot in LOTS:
        if counts[lot] < MIN_QC_PER_LOT:
            problems.append(f"{lot} cần ít nhất {MIN_QC_PER_LOT} box hợp lệ")

    if problems:
        print("CHƯA ĐẠT:")
        for problem in problems:
            print(f"- {problem}")
        return 1
    print("ĐẠT: qc.csv đủ điều kiện để chạy checkpoint lock.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
