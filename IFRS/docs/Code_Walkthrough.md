### Code Walkthrough – Mini IFRS 9 ECL Calculator

This document explains how `ecl_calculator.py` is structured and why each function exists, so you can discuss it clearly in interviews and extend it safely.

---

## File: `ecl_calculator.py`

High-level responsibilities:
- Build a sample portfolio in memory using `pandas`.
- Classify loans into IFRS 9 stages using simple rules.
- Select the correct PD based on stage.
- Apply a forward-looking factor and compute ECL per loan.
- Print a clean summary and the total portfolio ECL.

---

## Functions

- `build_sample_portfolio() -> pd.DataFrame`
  - Creates a small DataFrame with columns: `LoanID`, `EAD`, `PD12M`, `LifetimePD`, `LGD`, `DaysPastDue`, `SICR`.
  - Rationale: Keeps the project self-contained and runnable without external files.

- `classify_stage(days_past_due: int, sicr: bool) -> Stage`
  - Logic:
    - If `days_past_due > 90` → `Stage 3`.
    - Else, if `sicr` is True or `days_past_due > 30` → `Stage 2`.
    - Else → `Stage 1`.
  - Rationale: Mirrors simplified IFRS 9 backstops and SICR trigger.

- `select_pd(stage: Stage, pd_12m: float, pd_lifetime: float) -> float`
  - Logic:
    - `Stage 1` → `pd_12m`.
    - `Stage 2/3` → `pd_lifetime`.
  - Rationale: Stage 1 uses 12-month ECL; Stages 2/3 use lifetime ECL.

- `compute_ecl(ead: float, selected_pd: float, lgd: float, forward_factor: float) -> float`
  - Formula: `ECL = ead * selected_pd * lgd * forward_factor`.
  - Rationale: Central calculation; isolated for testability.

- `main()`
  - Parses `--factor` from CLI.
  - Builds DataFrame, computes derived columns `Stage`, `PD_Selected`, `ECL`.
  - Formats PD/LGD for printing and displays totals.

---

## Data Flow

1. `build_sample_portfolio()` → returns DataFrame.
2. `classify_stage()` → computes `Stage` for each row.
3. `select_pd()` → computes `PD_Selected` from `Stage`.
4. `compute_ecl()` → computes `ECL` using `EAD`, `PD_Selected`, `LGD`, and `--factor`.
5. Format and print → user-friendly output and total.

---

## Input/Output

- Input: `--factor` (float), default `1.10`.
- Output: Console table with columns `LoanID, Stage, EAD, PD_Selected, LGD, ECL` and total portfolio ECL.

---

## Extending the Script

- Scenario-weighted overlay:
  - Replace single `--factor` with multiple factors and weights; compute weighted ECL.
- Discounting:
  - Introduce a discount rate (EIR) and expected timing of losses; discount ECL to present value.
- Validation:
  - Add checks for PD/LGD in [0,1], non-negative EAD, and reasonable DPD ranges.
- Data I/O:
  - Add `--input_csv` and `--output_csv` arguments to read/write portfolios and results.
- Testing:
  - Extract functions into a separate module and add unit tests via `pytest`.

---

## Mini Examples

- Changing severity:
  - `python ecl_calculator.py --factor 0.95` (mild environment) vs `--factor 1.25` (stress).

- Adjusting data:
  - Edit the dictionaries in `build_sample_portfolio()` to change EAD, PDs, LGD, DPD or SICR.

This structure keeps the script readable, testable, and easy to discuss or extend in interviews. 