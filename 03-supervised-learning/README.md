# 03 · Supervised Learning

Learning from labelled examples. This module introduces classification, the most common supervised algorithms, and the bias–variance trade-off.

## Theory
- 📄 [Supervised Machine Learning Algorithms (slides)](supervised-learning-algorithms.pdf): classification vs regression, linear vs non-linear models, logistic regression with a worked loan-default example, L1 / L2 regularization

## Notebooks

| Notebook | What it covers | Run |
|----------|----------------|:---:|
| [01_knn_iris.ipynb](01_knn_iris.ipynb) | K-Nearest Neighbours on Iris, choosing *k* | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/narayann08/ML-algorithms/blob/main/03-supervised-learning/01_knn_iris.ipynb) |
| [02_naive_bayes_iris.ipynb](02_naive_bayes_iris.ipynb) | Gaussian Naive Bayes | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/narayann08/ML-algorithms/blob/main/03-supervised-learning/02_naive_bayes_iris.ipynb) |
| [03_model_comparison_iris.ipynb](03_model_comparison_iris.ipynb) | KNN vs Logistic Regression vs Decision Tree on the same data | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/narayann08/ML-algorithms/blob/main/03-supervised-learning/03_model_comparison_iris.ipynb) |
| [04_model_comparison_titanic.ipynb](04_model_comparison_titanic.ipynb) | KNN, Logistic Regression and Random Forest on Titanic (+ Penguins) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/narayann08/ML-algorithms/blob/main/03-supervised-learning/04_model_comparison_titanic.ipynb) |
| [05_bias_variance_tradeoff.ipynb](05_bias_variance_tradeoff.ipynb) | Seeing under- and overfitting by varying KNN's *k* | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/narayann08/ML-algorithms/blob/main/03-supervised-learning/05_bias_variance_tradeoff.ipynb) |

## Data
Iris, Titanic and Penguins load via `seaborn.load_dataset`, so no download is needed.

## Next
➡️ [04 · Regression](../04-regression/)
