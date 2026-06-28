"""
data_loader.py
──────────────
DATA PREPARATION UTILITY — NOT THE MAIN PROJECT

This script does ONE job only:
  Reads HA_Data.csv (66,587 rows) and writes it into the
  Raw_Data sheet of the Excel workbook so that all the
  Excel formulas have a data source to reference.

All analysis, formulas, named ranges, conditional formatting,
charts, and tables in the workbook were built in Microsoft Excel.
This file is a helper — not the analysis.

Usage:
    pip install -r requirements.txt
    python scripts/data_loader.py

Output:
    outputs/Hospital_Readmission_Excel_Analysis.xlsx
"""

import pandas as pd
import os

# ── Paths ─────────────────────────────────────────────────────────────────
DATA_PATH   = "data/HA_Data.csv"
OUTPUT_DIR  = "outputs"
OUTPUT_FILE = "outputs/Hospital_Readmission_Excel_Analysis.xlsx"

def load_data(path: str) -> pd.DataFrame:
    """Load and lightly clean the raw CSV."""
    df = pd.read_csv(path)
    # Drop auto-generated index column if present
    df = df.drop(columns=["index"], errors="ignore")
    print(f"  Loaded: {len(df):,} rows × {len(df.columns)} columns")
    return df

def write_to_excel(df: pd.DataFrame, output_path: str) -> None:
    """Write the DataFrame to the Raw_Data sheet in Excel."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with pd.ExcelWriter(output_path, engine="openpyxl") as writer:
        df.to_excel(writer, sheet_name="Raw_Data", index=False)
    print(f"  Written: {output_path}")
    size_mb = os.path.getsize(output_path) / 1024 / 1024
    print(f"  File size: {size_mb:.1f} MB")

def main():
    print("\n Hospital Readmission Analysis — Data Loader")
    print(" ─────────────────────────────────────────────")
    print(" Step 1 — Loading raw data...")
    df = load_data(DATA_PATH)

    print(" Step 2 — Writing to Excel Raw_Data sheet...")
    write_to_excel(df, OUTPUT_FILE)

    print("\n ✅  Done.")
    print(f"    Open {OUTPUT_FILE} in Microsoft Excel.")
    print("    All formulas will calculate automatically on open.\n")

if __name__ == "__main__":
    main()
