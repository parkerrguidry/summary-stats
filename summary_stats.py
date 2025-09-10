#!/usr/bin/env python3
"""
summary_stats.py
Reads a CSV and prints numeric mean/median and missing value counts.
"""
import argparse
from pathlib import Path
import sys

try:
    import pandas as pd
except Exception:
    print("This script requires pandas. Install with: python -m pip install pandas", file=sys.stderr)
    sys.exit(1)

def summarize(csv_path: Path):
    df = pd.read_csv(csv_path)
    total_rows = len(df)
    print(f"File: {csv_path}")
    print(f"Total rows: {total_rows}")
    print("-" * 40)

    missing = df.isna().sum()
    missing_nonzero = missing[missing > 0].sort_values(ascending=False)

    print("Missing values (count and percent):")
    if missing_nonzero.empty:
        print("  No missing values detected.")
    else:
        for col, count in missing_nonzero.items():
            pct = 100 * count / total_rows if total_rows else 0
            print(f"  {col}: {count} ({pct:.1f}%)")
    print("-" * 40)

    numeric = df.select_dtypes(include="number")
    if numeric.empty:
        print("No numeric columns found for mean/median.")
    else:
        print("Numeric columns (mean, median):")
        means = numeric.mean(skipna=True)
        medians = numeric.median(skipna=True)
        for col in numeric.columns:
            m = means[col]
            md = medians[col]
            miss = int(df[col].isna().sum())
            print(f"  {col}: mean={m:.4g}, median={md:.4g}, missing={miss}")
    print("-" * 40)

def main():
    p = argparse.ArgumentParser(description="Read CSV and print summary statistics.")
    p.add_argument("csv", help="Path to input CSV file")
    args = p.parse_args()

    csv_path = Path(args.csv)
    if not csv_path.exists():
        print(f"ERROR: file not found: {csv_path}", file=sys.stderr)
        sys.exit(2)

    summarize(csv_path)

if __name__ == "__main__":
    main()
