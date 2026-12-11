"""Quickly complete qc.csv with one confirmation per sampled box.

Usage:
    python scripts/fill_qc_interactive.py --qc ket-qua/qc.csv --reviewer P1

The tool never invents a review. It only writes values entered by the reviewer
and saves after every row, so an interrupted session can be resumed safely.
"""

import argparse
import csv
from pathlib import Path

FIELDS = ("lot", "frame", "box_id", "class", "lot_sha256", "reviewer", "code", "level", "note")
CODES = {"OK", *(f"E{i}" for i in range(1, 9))}
LEVELS = {"nang", "chinh", "nhe"}


def write_rows(path: Path, rows: list[dict[str, str]]) -> None:
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)


def ask(prompt: str, allowed: set[str], default: str = "") -> str:
    while True:
        value = input(f"{prompt}{f' [{default}]' if default else ''}: ").strip()
        value = value or default
        if value in allowed:
            return value
        print("Giá trị không hợp lệ: " + ", ".join(sorted(allowed)))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--qc", type=Path, default=Path("ket-qua/qc.csv"))
    parser.add_argument("--reviewer", required=True, help="P1, P2 hoặc P3")
    args = parser.parse_args()
    if args.reviewer not in {"P1", "P2", "P3"}:
        parser.error("reviewer phải là P1, P2 hoặc P3")

    with args.qc.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        rows = list(reader)
        if list(reader.fieldnames or ()) != list(FIELDS):
            parser.error("qc.csv không đúng 9 cột chuẩn")

    pending = [i for i, row in enumerate(rows) if not row.get("code") or not row.get("level")]
    print(f"Còn {len(pending)} dòng chưa điền. Enter ở note để dùng ghi chú mặc định.")
    for number, index in enumerate(pending, 1):
        row = rows[index]
        print(f"\n[{number}/{len(pending)}] {row['lot']} {row['frame']} {row['box_id']} {row['class']}")
        code = ask("Mã lỗi (OK nếu đúng)", CODES)
        level = "" if code == "OK" else ask("Mức độ", LEVELS)
        default_note = "Đã xác minh trên CVAT; pre-label cần Rework." if code != "OK" else "Đã xác minh trên CVAT; box đạt."
        note = input(f"Ghi chú [{default_note}]: ").strip() or default_note
        rows[index].update(reviewer=args.reviewer, code=code, level=level, note=note)
        write_rows(args.qc, rows)
        print("Đã lưu.")
    print(f"Hoàn tất điền {len(pending)} dòng vào {args.qc}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
