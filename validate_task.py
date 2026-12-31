#!/usr/bin/env python3
"""
SWYNEX VLSI Task 01 - Specify Logic
Run: python validate_task.py
Uses only Python's standard library.
"""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent
INPUT = HERE / "original_practice_data.csv"
OUTPUT = HERE / "working_output_rerun.csv"

def specify_logic(reset, enable, input_a, input_b):
    values = (reset, enable, input_a, input_b)
    if any(v is None or v == "" for v in values):
        raise ValueError("Missing input: all four logic inputs are required.")
    try:
        values = tuple(int(v) for v in values)
    except (TypeError, ValueError):
        raise ValueError("Invalid input: values must be integers 0 or 1.")
    if any(v not in (0, 1) for v in values):
        raise ValueError("Constraint violation: each logic input must be 0 or 1.")
    reset, enable, input_a, input_b = values
    return int((not reset) and enable and input_a and input_b)

def main():
    with INPUT.open(newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        required = ["case_id", "reset", "enable", "input_a", "input_b", "expected_output"]
        if reader.fieldnames != required:
            raise SystemExit(f"Unexpected CSV columns. Found: {reader.fieldnames}")
        rows = list(reader)

    output_rows = []
    for row in rows:
        observed = specify_logic(row["reset"], row["enable"], row["input_a"], row["input_b"])
        row["observed_output"] = observed
        row["matches_expected"] = str(observed) == str(row["expected_output"]).strip()
        output_rows.append(row)

    with OUTPUT.open("w", newline="", encoding="utf-8") as f:
        fields = list(output_rows[0].keys())
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(output_rows)

    matches = sum(1 for r in output_rows if r["matches_expected"])
    print(f"Processed {len(output_rows)} records.")
    print(f"Expected-output matches: {matches}/{len(output_rows)}")
    print(f"Output saved to: {OUTPUT.name}")

    # Validation tests: normal, missing input, invalid binary value.
    tests = [
        ("T01 normal", (0, 1, 1, 1), 1),
        ("T02 missing", (0, 1, None, 1), "reject"),
        ("T03 constraint", (0, 1, 2, 1), "reject"),
    ]
    for name, values, expected in tests:
        try:
            observed = specify_logic(*values)
            passed = observed == expected
            print(f"{name}: expected={expected}, observed={observed}, {'PASS' if passed else 'FAIL'}")
        except ValueError as exc:
            passed = expected == "reject"
            print(f"{name}: expected={expected}, observed=REJECTED ({exc}), {'PASS' if passed else 'FAIL'}")

if __name__ == "__main__":
    main()
