### Mini IFRS 9 Expected Credit Loss (ECL) Calculator

This is a concise, production-like, yet interview-friendly Python project that demonstrates how to compute IFRS 9 ECL on a tiny sample portfolio using `pandas`.

- **What it does**: Builds a 5-loan dataset, stages each loan, applies a forward-looking factor, computes ECL, and prints a clean summary table plus the total portfolio ECL.
- **Why it’s useful**: Shows end-to-end logic you can speak to in interviews, with finance and engineering clarity.
- **Keep it simple**: No databases, no frameworks—just clear Python and `pandas`.

---

### Key IFRS 9 Concepts (Finance 101)

- **EAD (Exposure at Default)**: The outstanding amount expected to be exposed if the borrower defaults.
- **PD (Probability of Default)**: Likelihood that the borrower will default.
  - **12-month PD**: Default probability over the next 12 months (Stage 1 usage).
  - **Lifetime PD**: Default probability over the remaining life of the loan (Stages 2 and 3 usage).
- **LGD (Loss Given Default)**: Proportion of the exposure that is not recovered if default occurs.
- **Days Past Due (DPD)**: Number of days a payment is overdue.
- **SICR (Significant Increase in Credit Risk)**: A flag indicating credit risk has significantly increased since origination.
- **Forward-looking factor (overlay)**: A scalar adjustment to reflect macroeconomic expectations (e.g., 1.10 for +10%). In real IFRS 9, forward-looking is typically scenario-based with probability weighting; here we keep it simple.

- **IFRS 9 staging (simplified)**:
  - **Stage 1**: Performing; no significant increase in credit risk and ≤ 30 DPD → use 12-month PD.
  - **Stage 2**: Significant increase in credit risk (SICR=True) or > 30 DPD → use lifetime PD.
  - **Stage 3**: Credit impaired (> 90 DPD) → use lifetime PD.

- **ECL formula**:  ECL = EAD × selected_PD × LGD × forward_looking_factor

This project uses simplified, interview-friendly thresholds and a single multiplicative overlay to illustrate the mechanics.

---

### Project Structure

- `ecl_calculator.py`: The runnable script with sample data and computations.
- `requirements.txt`: Minimal dependency list.
- `docs/IFRS9_ECL_Guide.md`: Finance-focused guide with worked examples.
- `docs/Code_Walkthrough.md`: Engineering walkthrough and extensibility.
- `docs/Interview_Playbook.md`: Talking points and Q&A for interviews.

---

### Quickstart (Windows PowerShell)

```powershell
cd IFRS
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r IFRS\requirements.txt
python IFRS\ecl_calculator.py --factor 1.10
```

If you prefer the default factor, you can omit `--factor`.

---

### Sample Output (with factor = 1.10)

```
=== Mini IFRS 9 ECL Summary ===
Forward-looking factor: 1.10
LoanID   Stage     EAD PD_Selected LGD    ECL
  L001 Stage 1 100000     2.00% 45%  990.00
  L002 Stage 2  50000    10.00% 50% 2750.00
  L003 Stage 2  75000     4.00% 40% 1320.00
  L004 Stage 3 120000    20.00% 60% 15840.00
  L005 Stage 1  30000     1.50% 35%  173.25
----------------------------------
Total portfolio ECL: 21,073.25
```

Numbers are for demonstration only.

---

### How to Explain in Interviews

- **Tell a clear story**:
  - I built a small IFRS 9 ECL engine using `pandas`.
  - It stages loans via transparent rules, selects the appropriate PD, applies an overlay, and computes ECL per loan and in total.
- **Defend simplifications**:
  - Single overlay instead of scenario-weighted models—to keep focus on mechanics.
  - Deterministic staging thresholds for demo; real SICR requires PD migration and governance.
  - No discounting; mention it explicitly as a realistic extension.
- **Discuss extensions**:
  - Add multi-scenario forward-looking (Base/Downside/Upside) with weights.
  - Introduce discounting of expected losses.
  - Parameterize thresholds, add segmentation (retail vs. corporate), incorporate collateral.
  - Read data from CSV/DB and write results to file; add tests.
- **Risk and controls**:
  - Data quality checks, backtesting PD/LGD, model validation, governance, versioning.

---

### Assumptions and Limitations

- PD and LGD are simple point estimates (no curves or time dependence).
- Lifetime PD is given; in practice, you’d derive it from term-structure models.
- No discounting; no curing/recovery timing; no interest accrual post default.
- Staging thresholds are simplified for demonstration.

---

### License

This project is provided for educational purposes without warranty. 