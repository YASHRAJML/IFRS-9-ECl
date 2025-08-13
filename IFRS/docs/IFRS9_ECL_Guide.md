### IFRS 9 Expected Credit Loss (ECL) – Practical Guide

This guide explains the finance concepts behind the mini ECL calculator, with simple rules, worked examples, and interview-ready talking points.

---

## Overview

- **Objective**: Estimate expected credit losses on financial assets, incorporating staging (credit risk), forward-looking information, and lifetime considerations.
- **Core idea**: ECL is an expected value of loss, not just observed defaults. It blends probability of default (PD), the loss given a default (LGD), and the exposure at default (EAD), adjusted by macroeconomic expectations.

---

## Key Inputs

- **EAD (Exposure at Default)**: Amount exposed if default occurs.
- **PD (Probability of Default)**:
  - **12-month PD**: Probability of default over the next 12 months.
  - **Lifetime PD**: Probability of default over the remaining life.
- **LGD (Loss Given Default)**: Portion of exposure not recovered in default.
- **Days Past Due (DPD)**: Overdue days. Thresholds are used as backstops for staging.
- **SICR**: Significant Increase in Credit Risk since initial recognition.
- **Forward-looking factor (overlay)**: Scalar that captures macroeconomic conditions (e.g., 1.10 = +10% ECL).

All PD and LGD inputs are decimals (e.g., 2% is 0.02; 45% is 0.45).

---

## Staging (Simplified)

- **Stage 1**: Performing
  - Criteria: `SICR=False` and `DPD ≤ 30`.
  - Measurement: 12-month ECL (use 12-month PD).
- **Stage 2**: Credit risk has increased significantly
  - Criteria: `SICR=True` or `DPD > 30`.
  - Measurement: Lifetime ECL (use Lifetime PD).
- **Stage 3**: Credit impaired
  - Criteria: `DPD > 90`.
  - Measurement: Lifetime ECL (use Lifetime PD).

Priority: Stage 3 overrides Stage 2/1; if `DPD > 90`, it is Stage 3 regardless of SICR.

---

## ECL Formula

ECL = EAD × Selected PD × LGD × Forward-looking Factor

- Stage 1: Selected PD = 12M PD
- Stage 2/3: Selected PD = Lifetime PD

This example omits discounting to present value. In production, ECL is typically discounted using the effective interest rate (EIR) to reflect timing of expected losses.

---

## Forward-looking Information

This mini-project uses a single **multiplicative overlay** to adjust all ECLs:
- Example: 1.10 increases ECL by 10%; 0.95 reduces ECL by 5%.

In production, IFRS 9 usually requires:
- Multiple macro scenarios (Base, Upside, Downside) with probability weights.
- Parameter-level linkages (PD, LGD, EAD) to macro variables (GDP, unemployment, HPI).

---

## Worked Examples

Using the included sample portfolio and a forward-looking factor of 1.10.

- Loan `L002`:
  - Inputs: EAD=50,000; PD12M=0.03; Lifetime PD=0.10; LGD=0.50; DPD=45; SICR=False
  - Staging: DPD > 30 → Stage 2 → Selected PD = Lifetime PD = 0.10
  - ECL = 50,000 × 0.10 × 0.50 × 1.10 = 2,750.00

- Loan `L004`:
  - Inputs: EAD=120,000; PD12M=0.05; Lifetime PD=0.20; LGD=0.60; DPD=120; SICR=True
  - Staging: DPD > 90 → Stage 3 → Selected PD = Lifetime PD = 0.20
  - ECL = 120,000 × 0.20 × 0.60 × 1.10 = 15,840.00

Portfolio ECL is the sum of loan-level ECLs.

---

## Practical Considerations (Real-World vs This Demo)

- **Discounting**: Real ECL is discounted to present value via EIR. This demo omits it.
- **SICR**: Determined by PD migration, qualitative indicators, and rebuttable presumptions (e.g., 30 DPD backstop). This demo uses a simple boolean flag and DPD thresholds.
- **PD and LGD**: In production, term structures and segments (retail, corporate) are common. This demo uses point estimates.
- **EAD**: May include undrawn commitments and credit conversion factors (CCFs). This demo uses a simple EAD.
- **Data quality and controls**: Validations for PD/LGD ranges, DPD logic, data completeness are essential in real systems.

---

## Edge Cases to Consider

- PD or LGD outside [0,1] → invalid input.
- Negative EAD → invalid input.
- DPD exactly on thresholds (30, 90) → clarify inclusivity/exclusivity. Here: `≤ 30` for Stage 1; `> 30` for Stage 2; `> 90` for Stage 3.
- SICR overrides Stage 1 when True (unless Stage 3 due to DPD).

---

## Governance and Controls (Interview Angle)

- **Model Governance**: Documentation, versioning, change management.
- **Validation**: Backtesting, benchmarking, sensitivity analysis.
- **Data Governance**: Lineage, completeness, accuracy, reconciliations.
- **Monitoring**: Threshold breaches, overrides, watchlists, scenario reviews.

---

## How to Extend This Demo

- Add scenario-weighted forward-looking ECL.
- Introduce discounting to present value with an EIR.
- Parameterize staging thresholds and add PD migration logic for SICR.
- Segment the portfolio (e.g., retail vs. corporate) with different LGD assumptions.
- Add CSV I/O and unit tests for each function.

This guide equips you to explain both the intuition and the mechanics of IFRS 9 ECL at an appropriate level for interviews and portfolio presentations. 