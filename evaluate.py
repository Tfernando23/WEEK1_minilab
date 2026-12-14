"""Runs every dataset and writes the observed results to evaluation.csv."""
import csv
from assistant import *
from test_assistant import load

rows = []
def add(tid, split, item, expected, actual):
    rows.append([tid, split, item, expected, actual, "PASS" if expected == actual else "FAIL"])

for split in ("dev", "heldout"):
    for i, c in enumerate(load(split), 1):
        add(f"{split}-{i:02}", split, c["message"], c["expected"], route(c["message"]).get("category", "error"))
for i, c in enumerate(load("invalid"), 1):
    try:
        validate(c["raw"]); actual = "accepted"
    except ValidationError as e:
        actual = str(e)
    add(f"invalid-{i:02}", "invalid", c["name"], c["expected"], actual)

with open(ROOT / "evaluation.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["id", "split", "input", "expected", "actual", "status"])
    w.writerows(rows)
print("MODE: mock (no model inference)")
for split in ("dev", "heldout", "invalid"):
    part = [r for r in rows if r[1] == split]
    print(f"{split}: {sum(r[5] == 'PASS' for r in part)}/{len(part)}")
for r in rows:
    if r[5] == "FAIL":
        print("FAIL", r[0], r[2], "| expected", r[3], "| got", r[4])
