"""Create CVAT tasks for reviewed fixed-lot JSON files and upload cuboids.

Example:
    python scripts/create_fixed_tasks.py --group 062 --lot 5 --lot 6 \
        --host http://localhost:8080 --user admin

The script creates D25-<GROUP>-lo<N>-fixed from data/lo<N>/cvat.zip and
ket-qua/lo<N>_fixed.json. It never overwrites a task that already has
annotations.
"""

import argparse
import json
from pathlib import Path

from prelabel import cvat_client, push_boxes, push_into


ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--group", required=True)
    parser.add_argument("--lot", type=int, action="append", required=True, choices=range(1, 7))
    parser.add_argument("--data", type=Path, default=ROOT / "data")
    parser.add_argument("--fixed-dir", type=Path, default=ROOT / "ket-qua")
    parser.add_argument("--host", required=True)
    parser.add_argument("--user", required=True)
    args = parser.parse_args()

    labels = json.loads((ROOT / "templates" / "cvat_labels.json").read_text(encoding="utf-8"))
    jobs = []
    group = args.group.strip().upper()
    for number in dict.fromkeys(args.lot):
        name = f"D25-{group}-lo{number}-fixed"
        lot_dir = args.data / f"lo{number}"
        archive = lot_dir / "cvat.zip"
        fixed = args.fixed_dir / f"lo{number}_fixed.json"
        if not archive.is_file():
            parser.error(f"thiếu {archive}")
        if not fixed.is_file():
            parser.error(f"thiếu {fixed}")
        jobs.append((name, archive, fixed))

    with cvat_client(args) as client:
        for name, archive, fixed in jobs:
            matches = [task for task in client.tasks.list() if task.name == name]
            if len(matches) > 1:
                raise ValueError(f"{name}: có nhiều task trùng tên")
            if matches:
                task = matches[0]
                task.fetch()
                print(f"{name}: dùng task {task.id}.")
                if getattr(task, "size", 0) == 0:
                    task.upload_data([str(archive)])
                    task.fetch()
            else:
                task = client.tasks.create_from_data(spec={"name": name, "labels": labels},
                                                     resources=[str(archive)])
                print(f"{name}: đã tạo task {task.id}.")
            push_into(task, push_boxes(fixed), task_name=name)


if __name__ == "__main__":
    main()
