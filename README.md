# Alcyone CDC/NCHS NHIS 2023–2024 Starter (Free MIT Edition)

Zero-friction starter utilities for **CDC/NCHS National Health Interview Survey (NHIS)** research:
1. **`nhis_weight_calc.py`** — Pooled multi-year sample weight divider & prevalence quick-check CLI.
2. **1,000-Adult Sample** (`examples/nhis_2023_2024_sample_1000.csv`) + Python & R `survey::svydesign` quickstarts.

## Quickstart

```bash
pip install -r requirements.txt
python3 nhis_weight_calc.py --years 2
# Optional R complex survey check (requires 'survey' package):
Rscript quickstart_nhis.R
```

## Full CDC/NCHS NHIS 2023–2024 Clean Data Kit

Need all **`62,151`** pooled U.S. adults × **`37`** harmonized variables (`ppsu`, `pstrat`, `wtfa_2yr`, chronic conditions, `DEPEV_A` depression, `ANXEV_A` anxiety, healthcare cost barriers, ER/hospital utilization) in **Parquet, CSV.gz, Stata `.dta`, and R `.rds`**, plus Python/R/Stata survey models and the full audit pipeline?

- **Alcyone CDC/NCHS NHIS Clean Data Kit**: https://alcyonecraft.gumroad.com/l/nhis-clean-data-kit?utm_source=github&utm_medium=readme&utm_campaign=a13_starter
- **Complete Researcher Suite Bundle**: https://alcyonecraft.gumroad.com/l/complete-researcher-suite?utm_source=github&utm_medium=readme&utm_campaign=a13_bundle
- **Free 6-in-1 Browser QA Tools**: https://alcyonecraft.github.io/tools.html?utm_source=github&utm_medium=readme&utm_campaign=a13_tools
- Use code **`GITHUB20`** at checkout for an extra **20% off** (`LAUNCH20` also active).
