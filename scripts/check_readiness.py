#!/usr/bin/env python3
"""Check that readiness_scores.csv exists and print basic info."""
import pathlib
import sys

import pandas as pd


def main():
    p = pathlib.Path("data/processed/readiness_scores.csv")
    print("path:", p)
    print("exists:", p.exists())
    if not p.exists():
        print("readiness CSV not found")
        sys.exit(2)
    df = pd.read_csv(p)
    print("rows:", len(df))
    print("columns:", list(df.columns))
    print("preview:")
    print(df.head(3).to_csv(index=False))


if __name__ == "__main__":
    main()
