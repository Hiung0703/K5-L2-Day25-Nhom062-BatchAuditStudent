"""Record human CVAT observations into audit_log.csv without duplicate openings.

Run while reviewing local/audit_queue.csv in CVAT:
    python scripts/record_audit.py local/audit_queue.csv \
        --log ket-qua/audit_log.csv --reviewer P1

The script never marks a box opened until the reviewer confirms it and refuses
to exceed the 40-opening budget.
"""

import argparse
import csv
from pathlib import Path


FIELDS = ("lot", "frame", "box_id", "class", "pass", "reviewer", "opened",
          "code", "level", "scope", "fixed", "note")
VALID_CODES = {"OK", *(f"E{i}" for i in range(1, 9))}
VALID_LEVELS = {"", "nhe", "chinh", "nang"}


def read_rows(path):
    with Path(path).open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def key(row):
    return row["lot"], row["frame"], row["box_id"]


def read_log(path):
    path = Path(path)
    if not path.exists():
        return [], set()
    with path.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    opened = {key(row) for row in rows if row.get("opened", "").upper() == "Y"}
    return rows, opened


def write_log(path, rows):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)


def ask(prompt, default=""):
    suffix = f" [{default}]" if default else ""
    value = input(f"{prompt}{suffix}: ").strip()
    return value or default


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("queue", type=Path)
    parser.add_argument("--log", type=Path, default=Path("ket-qua/audit_log.csv"))
    parser.add_argument("--reviewer", required=True, choices=("P1", "P2", "P3"))
    parser.add_argument("--pass", dest="audit_pass", default="2")
    parser.add_argument("--lots", nargs="+", help="chỉ ghi các lô được liệt kê")
    args = parser.parse_args()

    existing, opened = read_log(args.log)
    budget_left = 40 - len(opened)
    if budget_left <= 0:
        parser.error("đã dùng hết ngân sách 40 lượt mở box")

    additions = []
    allowed_lots = set(args.lots or ())
    for candidate in read_rows(args.queue):
        if allowed_lots and candidate["lot"] not in allowed_lots:
            continue
        if key(candidate) in opened:
            continue
        print(f"\n{candidate['lot']} {candidate['frame']} {candidate['box_id']} "
              f"{candidate['class']} pp_id={candidate.get('pp_id', '')} "
              f"gợi ý={candidate.get('codes', '')}")
        opened_now = ask("Đã mở và kiểm tra box trong CVAT? Y/N", "Y").upper()
        if opened_now != "Y":
            continue
        if len(opened) + len(additions) >= 40:
            print("Đã đủ 40 lượt; dừng trước candidate tiếp theo.")
            break
        code = ask("Mã lỗi E1-E8 hoặc OK", candidate.get("codes", "").split("+")[0] or "OK").upper()
        if code not in VALID_CODES:
            parser.error(f"mã lỗi không hợp lệ: {code}")
        level = ask("Mức nhe/chinh/nang; để trống nếu OK", "" if code == "OK" else "chinh").lower()
        if level not in VALID_LEVELS or (code != "OK" and not level):
            parser.error("mức lỗi không hợp lệ hoặc đang bỏ trống mức của lỗi")
        scope = ask("Phạm vi box/batch", "" if code == "OK" else "batch").lower()
        fixed = ask("Đã sửa box? Y/N", "N").upper()
        note = ask("Ghi chú bằng chứng", candidate.get("note_suggestion", ""))
        if not note:
            parser.error("ghi chú bằng chứng không được để trống")
        additions.append({
            "lot": candidate["lot"], "frame": candidate["frame"], "box_id": candidate["box_id"],
            "class": candidate["class"], "pass": args.audit_pass, "reviewer": args.reviewer,
            "opened": "Y", "code": code, "level": level, "scope": scope,
            "fixed": fixed, "note": note,
        })
        write_log(args.log, existing + additions)

    write_log(args.log, existing + additions)
    print(f"Đã ghi {len(additions)} lượt mới; còn {40 - len(opened) - len(additions)} lượt.")


if __name__ == "__main__":
    main()
