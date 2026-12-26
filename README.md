# Factors Related to Loan Interest Rates

**للقراءة:** فك الضغط وافتح [التقرير النهائي](06_Final_Project/Final_Report.pdf). لو حابب تشوف كيف طلعت الأرقام، افتح [الدفتر النهائي](06_Final_Project/Final_Notebook.ipynb). ما تحتاج Python لقراءة التقرير.

## What we tried

Take two loans that are both 20% of someone's yearly income. Would we give them the same fitted rate? Our first model does. The rates in the CSV can be quite far apart, though. We tried adding a few more numbers, then adding the loan grade, to see what the first line was missing.

- **Q1 — Which number is closest to the rate?** Amount leads Pearson (`r = 0.1459`); loan / income leads Spearman (`ρ = 0.1265`). Neither link is strong.
- **Q2 — What if we use all six numbers?** On test loans, M2 explains just **2.84%** of the variation in rates. The average absolute miss is about **2.65 percentage points**.
- **Q3 — What if we know the grade?** M3 gets test R² = **0.9030**, with MAE down to **0.7871 points**. Mean rates already go from 7.35% for A to 20.25% for G in the complete rows. We don't know when the grade was set. That's a good fit to **recorded** prices, not a way to quote a new loan before grading.
- **Q4 — Do the model checks look OK?** Not all of them. The residuals aren't normal, and their variance isn't constant for M2 or M3. We used HC3 standard errors for those two fits. Training and test errors are close on this split, but that doesn't prove every loan is independent.

## Where we put things

| File or folder | What's in it |
|---|---|
| [Final report (PDF)](06_Final_Project/Final_Report.pdf) · [Word copy](06_Final_Project/Final_Report.docx) | The study, figures and references. Section 8 walks through the code. |
| [Final notebook](06_Final_Project/Final_Notebook.ipynb) | The run with all three models, the saved plots and the test results. This is the one to rerun. |
| `01_Dataset/` | The original `credit_risk_dataset.csv` and our source note. No extra download. |
| `02_Abdelrahman/` | Descriptive statistics, Pearson, the simple line and its errors. |
| `03_Yousef/` | Exploration, Spearman, the simple model, the [dictionary](03_Yousef/Data_Dictionary.xlsx) and the [quality report](03_Yousef/Data_Quality_Report.docx). |
| `04_Walaa/` | Plots, model comparisons, literature notes and the reference list. |

## A few notes about the rows

Source: laotse, [Credit Risk Dataset](https://www.kaggle.com/datasets/laotse/credit-risk-dataset), Kaggle. Simulated data, 32,581 rows and 12 columns. We fit **`loan_int_rate`**, not `loan_status`. Status is about what happened to the loan later; using it as an input would give the model information it shouldn't have.

- A rate is missing in 3,116 rows, years at work in 895. Some overlap. Keeping all six numeric inputs and the rate gives 28,638 complete rows for every model. We didn't fill the gaps with zeros.
- Exact copies stay in the same group. We split the groups 80/20 with `random_state=42`: 22,901 train rows, 5,737 test rows. No exact record on both sides.
- We checked unusually high ages, years at work and incomes separately. Dropping incomplete rows can change which borrowers we see: gaps in employment length go with more defaults in this file.
- No loan ID, no timeline, and we didn't fit the other categories besides grade. These links aren't causes or evidence about today's customers.

## To run it again

Unzip the **whole** folder first. Start in the folder with `requirements.txt`. We used Python 3.11.2.

```bash
python -m venv .venv
# macOS/Linux:
source .venv/bin/activate
# On Windows PowerShell use this instead: .\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m nbconvert --to notebook --execute --output Final_Notebook.rerun.ipynb 06_Final_Project/Final_Notebook.ipynb
```

The last command writes a new notebook next to the original. If you prefer clicking through the cells, install JupyterLab in that same environment (`python -m pip install jupyterlab`), run `jupyter lab`, open the final notebook and choose **Restart Kernel and Run All Cells**. Keep `01_Dataset` in place so the relative paths still work.

## Our team

Data Science · Dr. Khaled Almghari · December 2026

- **Abdelrahman Adli Baraka** led the project, picked the data and organised the files. Wrote the title, introduction, problem, aims, questions and scope. Put together the first studies and references and worked on descriptive statistics, Pearson, simple regression and error checks.
- **Yousif Khaled Al Bayouk** checked the fields, missing values, repeats and extremes, and made the dictionary and quality report. Worked on Spearman, checked regression errors and covered studies 8–14.
- **Walaa Al Madhoon** made the plots, compared the models with and without grade and checked their errors and assumptions. Organised the literature review and references and covered studies 15–21.

There are 21 study notes. Reference [22] is the dataset. Where the available notes didn't give a paper's programming language, we didn't guess one.
