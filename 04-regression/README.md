# 04 · Regression

Predicting numbers with linear regression, and probabilities and classes with logistic regression.

## Theory
- 📄 [Regression Analysis (slides)](regression.pdf): terminology, types of regression, calculating slope and intercept by hand step by step, the error term

## Notebooks

| Notebook | What it covers | Run |
|----------|----------------|:---:|
| [01_linear_regression_wine_quality.ipynb](01_linear_regression_wine_quality.ipynb) | Linear Regression on the Wine Quality dataset | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/narayann08/ML-algorithms/blob/main/04-regression/01_linear_regression_wine_quality.ipynb) |
| [02_logistic_regression_iris_binary.ipynb](02_logistic_regression_iris_binary.ipynb) | Binary logistic regression on Iris | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/narayann08/ML-algorithms/blob/main/04-regression/02_logistic_regression_iris_binary.ipynb) |
| [03_logistic_regression_iris_extended.ipynb](03_logistic_regression_iris_extended.ipynb) | Extended logistic regression walkthrough on Iris | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/narayann08/ML-algorithms/blob/main/04-regression/03_logistic_regression_iris_extended.ipynb) |
| [04_logistic_regression_titanic.ipynb](04_logistic_regression_titanic.ipynb) | Logistic regression on Titanic, plus a cat-vs-dog image example | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/narayann08/ML-algorithms/blob/main/04-regression/04_logistic_regression_titanic.ipynb) |

## Data
`wine_quality.csv` from [`datasets/`](../datasets/). Iris and Titanic load via `seaborn`.

> **Notes:** the cat-vs-dog section of `04_…` needs the `PetImages` dataset (see [`datasets/README.md`](../datasets/README.md)). A few cells in `03_…` read `iris.csv` / `user.csv`, which aren't included; use `seaborn.load_dataset("iris")` instead.

## Next
➡️ [05 · Decision Trees](../05-decision-trees/)
