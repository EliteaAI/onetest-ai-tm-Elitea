"""EL-7477 test script: sums the 'points' column of a CSV file."""
import csv
import sys


def main(path):
    with open(path, newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    total = sum(int(r["points"]) for r in rows)
    print(f"RESULT-7477: rows={len(rows)} total_points={total}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "assets/sample-data.csv")
