#!/usr/bin/env python3
"""MIT Starter: NHIS pooled multi-year weight divider + sample prevalence check."""
from __future__ import annotations
import argparse
from pathlib import Path
import numpy as np
import pandas as pd


def main() -> None:
    parser = argparse.ArgumentParser(description="NHIS pooled weight utility & sample quickstart.")
    parser.add_argument("--years", type=int, default=2, help="Number of pooled NHIS annual releases")
    args = parser.parse_args()
    print(f"NHIS pooled multiplier for {args.years} years: WTFA_A / {args.years} (= {1.0/args.years:.4f})")
    sample = Path("examples/nhis_2023_2024_sample_1000.csv")
    if sample.exists():
        df = pd.read_csv(sample)
        w = df["wtfa_2yr"].fillna(0)
        m = df["hypertension_dx"].notna() & (w > 0)
        print(f"Loaded {len(df):,} sample NHIS adults | Weighted HTN prevalence: {np.average(df.loc[m, 'hypertension_dx'], weights=w.loc[m])*100:.2f}%")


if __name__ == "__main__":
    main()
