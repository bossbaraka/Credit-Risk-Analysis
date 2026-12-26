# Credit Risk Analysis — Factors Related to Loan Interest Rates

A Data Science course project studying which borrower/loan characteristics are associated with the
**loan interest rate** in the (simulated) Kaggle Credit Risk Dataset, using correlation and linear regression.

> **Honest headline:** the six numeric characteristics jointly explain only ≈3% of rate variation
> (held-out R² = 0.028). Loan grade "explains" ≈90% — but it is consistent with the same pricing
> assessment as the rate, so that model describes the lender's price schedule rather than
> discovering an independent predictor. See `06_Final_Project/Final_Report.pdf` §7–9.

## Research questions

- **Q1** Which numeric variables show the strongest associations with rates?
- **Q2** How much variation can the six numeric variables explain *without* grade?
- **Q3** How much does adding loan grade change the fit — and how should that be interpreted?
- **Q4** Do regression assumptions hold, and do conclusions survive held-out evaluation + robust (HC3) inference?

## Key findings

| Question | Answer |
|---|---|
| Q1 — strongest associations | `loan_amnt` (Pearson r = 0.146) and `loan_percent_income` (r = 0.124); Spearman reverses the order (0.105 vs 0.127). All weak. |
| Q2 — six numbers, no grade (M2) | Held-out R² = 0.028, MAE = 2.65 pts on 5,737 loans; exact duplicates cannot cross splits. |
| Q3 — adding grade (M3) | Held-out R² = 0.903, MAE = 0.79 pts — a descriptive pricing decomposition (grade bands: A ≈ 7.3% → G ≈ 20.3%), **not** an independent forecasting discovery. |
| Q4 — assumptions | M2/M3 residuals are heteroscedastic (M2 Breusch–Pagan p ≈ 2×10⁻¹³) and non-normal → HC3 robust SEs used for both; train ≈ test performance throughout. |

Outcome: `loan_int_rate` (%). `loan_status` (default) is deliberately **excluded** as a predictor —
repayment happens after pricing, so using it would be temporal leakage. Everything here is
association, not causation. Correlation does not imply causation.

## Repository structure

```
01_Dataset/
  credit_risk_dataset.csv        32,581 loans x 12 variables (Kaggle, simulated)
  Dataset_Source.txt             source, URL, variable notes
02_Abdelrahman/                  descriptive statistics, Pearson, simple regression
03_Yousef/                       data exploration & quality report, Spearman, simple regression
04_Walaa/                        visualization, multiple regression (+grade), model evaluation
06_Final_Project/
  Final_Notebook.ipynb           INTEGRATED final analysis — run this one top-to-bottom
  Final_Report.pdf               full print-ready report, matching the DOCX
  Final_Report.docx              full written report
PROJECT_EVALUATION.md            independent review + record of the repairs applied
requirements.txt  .gitignore  README.md
```

> The three member folders hold the staged team work; `06_Final_Project/Final_Notebook.ipynb` merges,
> corrects and extends them (held-out evaluation, HC3 inference, outlier sensitivity, missingness-bias
> check, honest grade framing). Earlier duplicate copies of the whole project were merged into this
> single tree — there is now exactly one copy of everything.

## How to run

```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
jupyter lab        # then open 06_Final_Project/Final_Notebook.ipynb, Run All
# or headless:
python -m nbconvert --to notebook --execute --inplace 06_Final_Project/Final_Notebook.ipynb
```

- Python ≥ 3.11. Library versions are pinned in `requirements.txt`.
- All notebooks use **relative paths** (`../01_Dataset/credit_risk_dataset.csv`); the final notebook
  also searches upward for the dataset, so it runs from any folder in the repo.
- Analysis sample: **28,638 complete-case loans** (same rows for every model); grouped train/test split
  80/20 with `random_state=42` (22,901 train / 5,737 test). Exact duplicate records stay in the same split.

## Data

- Source: laotse, *Credit Risk Dataset*, Kaggle — https://www.kaggle.com/datasets/laotse/credit-risk-dataset
- Simulated data: 32,581 loans, 12 variables. Missingness only in `loan_int_rate` (9.56%) and
  `person_emp_length` (2.75%). Full audit: `03_Yousef/Data_Quality_Report.docx`; dictionary:
  `03_Yousef/Data_Dictionary.xlsx`.
- Variables: `person_age`, `person_income`, `person_home_ownership`, `person_emp_length`,
  `loan_intent`, `loan_grade`, `loan_amnt`, `loan_int_rate`, `loan_status`,
  `loan_percent_income`, `cb_person_default_on_file`, `cb_person_cred_hist_length`.

## Team

Data Science (Dr. Khaled Almghari), December 2026.

- **Abdelrahman Adli Baraka — project lead, coordination and baseline analysis:** organized the project and selected the dataset; drafted the title, introduction, problem, objectives, questions and scope; compiled the initial studies and references; developed descriptive statistics, Pearson correlation, simple regression and error analysis.
- **Yousif Khaled Al Bayouk — data quality and rank association:** explored the data; documented variables, missing values, duplicates and extreme observations; produced the data dictionary and quality report; calculated Spearman correlations, checked regression errors and reviewed studies 8–14.
- **Walaa Al Madhoon — visualization, model comparison and literature:** prepared charts; compared models with and without grade; evaluated assumptions and model performance; organized the literature review and references and reviewed studies 15–21.

## Limitations

Simulated data (no real-market claim) · complete cases only (employment-length missingness is associated
with default) · exact duplicate records are retained in the main sample but grouped before splitting; no loan ID
can establish whether identical rows are distinct loans · categorical predictors not modelled · grade's timing
vs the rate is undocumented in the source file · associations only, never causal effects. The literature review
records where programming languages were not documented in the material available to the team.
