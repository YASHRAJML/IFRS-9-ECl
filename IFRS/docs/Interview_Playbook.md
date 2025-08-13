### Interview Playbook – Mini IFRS 9 ECL Project

Use these structured talking points to explain the project clearly and confidently in interviews.

---

## Your Narrative (60–90 seconds)

- I built a compact IFRS 9 Expected Credit Loss calculator in Python using `pandas`.
- It stages loans with transparent rules (DPD and SICR), selects the appropriate PD (12M vs Lifetime), applies a forward-looking macro overlay, and computes ECL per loan and in total.
- The project is intentionally simple but production-like: clear functions, typed signatures, and easily extensible (e.g., scenario-weighting, discounting, CSV I/O, tests).

---

## What to Highlight

- Finance correctness at the right level:
  - Stage 1 → 12-month ECL; Stage 2/3 → lifetime ECL.
  - Stage 3 threshold at >90 DPD; SICR and >30 DPD push loans to Stage 2.
  - ECL formula: EAD × PD × LGD × forward-looking factor.
- Forward-looking information:
  - I implemented a single overlay for clarity; in real IFRS 9, we probability-weight scenarios.
- Simplifications and extensions:
  - No discounting here; a realistic next step is PV using EIR.
  - PD/LGD are point estimates; can be made term-structured and segment-specific.
  - Data is in-memory for portability; can be moved to CSV/DB with validations.

---

## Common Questions and Model Answers

- Q: Why do Stage 2 and Stage 3 use lifetime PD?
  - A: Because credit risk has increased (Stage 2) or is impaired (Stage 3), IFRS 9 requires lifetime ECL, not just 12-month.

- Q: How did you incorporate forward-looking information?
  - A: I used a multiplicative overlay (e.g., 1.10). In production, I’d implement base/upside/downside scenarios with probabilities and link macro drivers to PD/LGD/EAD.

- Q: What is SICR and how is it determined?
  - A: Significant Increase in Credit Risk since origination; determined by PD migration, backstops like 30 DPD, and qualitative indicators. I use a simple boolean plus DPD thresholds for demo.

- Q: Why no discounting?
  - A: To keep the demo focused. I’d discount expected losses to present value using the effective interest rate if timing of losses is modeled.

- Q: How would you validate this model?
  - A: Data checks (ranges, completeness), backtesting default rates, benchmarking LGD, sensitivity analysis on overlays, and governance for changes.

- Q: How would you productionize?
  - A: Add CSV/DB I/O, schema validations, tests (unit/integration), logging, config management, CI, and audit-friendly documentation.

---

## Short Whiteboard Example

- Given: EAD=100,000; 12M PD=2%; Lifetime PD=6%; LGD=45%; DPD=0; SICR=False; Factor=1.10
- Stage: Stage 1 → PD=2%
- ECL = 100,000 × 0.02 × 0.45 × 1.10 = 990

Then contrast with Stage 2 using Lifetime PD=6% → 2,970 ECL.

---

## Red Flags to Avoid

- Confusing PD and LGD units (percent vs decimal).
- Forgetting Stage 3 rule at >90 DPD.
- Claiming forward-looking must be overlay-only; clarify scenario-weighting in real IFRS 9.

---

## One-slide Summary (optional)

- Purpose: Illustrate IFRS 9 ECL calculation end-to-end.
- Inputs: EAD, PD (12M/Lifetime), LGD, DPD, SICR, Macro Factor.
- Staging: Stage 1 (≤30, no SICR); Stage 2 (>30 or SICR); Stage 3 (>90).
- ECL: EAD × PD × LGD × Factor; sum over loans.
- Extensions: scenarios, discounting, segmentation, CSV I/O, tests. 