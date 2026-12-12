# 02 · Data Preprocessing & Exploratory Data Analysis

Real data is messy. Before training any model you need to clean it, understand it, and know how sampling works.

## Notebooks

| Notebook | What it covers |
|----------|----------------|
| [01_data_cleaning_sales_hospital_invoices.ipynb](01_data_cleaning_sales_hospital_invoices.ipynb) | Cleaning real-world Excel files: missing values, wrong types, duplicates, messy headers |
| [02_eda_wine_quality.ipynb](02_eda_wine_quality.ipynb) | Distributions, correlations and outliers in the Wine Quality dataset |
| [03_eda_student_performance.ipynb](03_eda_student_performance.ipynb) | EDA on a student dataset |
| [04_eda_student_performance_questions.ipynb](04_eda_student_performance_questions.ipynb) | Question-driven EDA: answering specific questions from data |
| [05_sampling_and_clt_tips.ipynb](05_sampling_and_clt_tips.ipynb) | Random sampling, Central Limit Theorem, simple regression on the Tips dataset |

## Data
From [`datasets/`](../datasets/): the `*.xlsx` files, `wine_quality.csv`, `students_performance.csv`. Tips loads via `seaborn`.

> **Notes:** `01_data_cleaning…` also references a `1.-Sales-Data-1.xlsx` file that isn't included; skip that cell. `03_eda_student_performance` expects a `student_data.csv` file that isn't included either.

## Next
➡️ [03 · Supervised Learning](../03-supervised-learning/)
