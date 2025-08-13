"""
IFRS 9 Expected Credit Loss (ECL) - Mini Calculator

This script builds a tiny, self-contained example of an IFRS 9 ECL calculator
using pandas. It:

- Creates a small sample portfolio of loans (3–5 rows) with the fields required
  for a basic ECL calculation
- Classifies each loan into Stage 1, Stage 2, or Stage 3 per simplified rules
- Applies a forward-looking macroeconomic factor (overlay)
- Computes ECL = EAD × selected_PD × LGD × forward_looking_factor
- Prints a clean summary table and the total portfolio ECL

Run:
    python ecl_calculator.py --factor 1.1

Requires:
    pandas
"""

from __future__ import annotations

import argparse
from typing import Literal

import pandas as pd


Stage = Literal["Stage 1", "Stage 2", "Stage 3"]


def classify_stage(days_past_due: int, sicr: bool) -> Stage:
	"""Classify loan into IFRS 9 stage using simplified, interview-friendly rules.

	Rules:
	- Stage 3: days_past_due > 90 (credit impaired)
	- Stage 2: sicr is True OR days_past_due > 30
	- Stage 1: otherwise
	"""
	if days_past_due > 90:
		return "Stage 3"
	if sicr or days_past_due > 30:
		return "Stage 2"
	return "Stage 1"


def select_pd(stage: Stage, pd_12m: float, pd_lifetime: float) -> float:
	"""Select the appropriate PD based on stage.

	- Stage 1 → 12-month PD
	- Stage 2/3 → Lifetime PD
	"""
	if stage == "Stage 1":
		return pd_12m
	return pd_lifetime


def compute_ecl(ead: float, selected_pd: float, lgd: float, forward_factor: float) -> float:
	"""Compute Expected Credit Loss.

	Formula: ECL = EAD × selected_PD × LGD × forward_looking_factor
	"""
	return ead * selected_pd * lgd * forward_factor


def build_sample_portfolio() -> pd.DataFrame:
	"""Create a small sample portfolio consistent with the problem statement."""
	data = [
		{
			"LoanID": "L001",
			"EAD": 100_000.0,
			"PD12M": 0.0200,
			"LifetimePD": 0.0600,
			"LGD": 0.45,
			"DaysPastDue": 0,
			"SICR": False,
		},
		{
			"LoanID": "L002",
			"EAD": 50_000.0,
			"PD12M": 0.0300,
			"LifetimePD": 0.1000,
			"LGD": 0.50,
			"DaysPastDue": 45,
			"SICR": False,
		},
		{
			"LoanID": "L003",
			"EAD": 75_000.0,
			"PD12M": 0.0100,
			"LifetimePD": 0.0400,
			"LGD": 0.40,
			"DaysPastDue": 10,
			"SICR": True,
		},
		{
			"LoanID": "L004",
			"EAD": 120_000.0,
			"PD12M": 0.0500,
			"LifetimePD": 0.2000,
			"LGD": 0.60,
			"DaysPastDue": 120,
			"SICR": True,
		},
		{
			"LoanID": "L005",
			"EAD": 30_000.0,
			"PD12M": 0.0150,
			"LifetimePD": 0.0500,
			"LGD": 0.35,
			"DaysPastDue": 25,
			"SICR": False,
		},
	]
	return pd.DataFrame(data)


def format_as_percentage(value: float, decimals: int = 2) -> str:
	"""Format a decimal fraction as a percentage string for display."""
	return f"{value * 100:.{decimals}f}%"


def main() -> None:
	parser = argparse.ArgumentParser(description="Mini IFRS 9 ECL calculator")
	parser.add_argument(
		"--factor",
		type=float,
		default=1.10,
		help="Forward-looking macroeconomic factor (e.g., 1.10 for +10%). Default: 1.10",
	)
	args = parser.parse_args()

	forward_factor: float = args.factor

	# Build the sample portfolio
	df = build_sample_portfolio()

	# Derive stage, selected PD, and ECL
	df["Stage"] = df.apply(lambda r: classify_stage(int(r["DaysPastDue"]), bool(r["SICR"])), axis=1)
	df["PD_Selected"] = df.apply(lambda r: select_pd(r["Stage"], float(r["PD12M"]), float(r["LifetimePD"])), axis=1)
	df["ECL"] = df.apply(lambda r: compute_ecl(float(r["EAD"]), float(r["PD_Selected"]), float(r["LGD"]), forward_factor), axis=1)

	# Reorder and format for display
	display_df = df[["LoanID", "Stage", "EAD", "PD_Selected", "LGD", "ECL"]].copy()

	# Optional pretty display columns (percentages for PD and LGD)
	display_df["PD_Selected"] = display_df["PD_Selected"].apply(lambda v: format_as_percentage(float(v), 2))
	display_df["LGD"] = display_df["LGD"].apply(lambda v: format_as_percentage(float(v), 0))

	total_ecl = float(df["ECL"].sum())

	print("\n=== Mini IFRS 9 ECL Summary ===")
	print(f"Forward-looking factor: {forward_factor:.2f}")
	print(display_df.to_string(index=False))
	print("-" * 34)
	print(f"Total portfolio ECL: {total_ecl:,.2f}")


if __name__ == "__main__":
	main() 