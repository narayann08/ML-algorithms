# Machine Learning Resources

Free, beginner-friendly material for learning Machine Learning: **theory slides**, **hands-on Jupyter notebooks**, **datasets**, **end-to-end projects** and **practice questions**, arranged as a step-by-step learning path.

Each topic folder has the slides for the theory and the notebooks that put it into practice, so you can read first and then code.

---

## Learning Path

| # | Topic | Theory | Practice | What you'll learn |
|---|-------|:------:|:--------:|-------------------|
| 01 | [Introduction to ML](01-introduction/) | ✅ | — | What ML is, types of learning, ML workflow |
| 02 | [Data Preprocessing & EDA](02-data-preprocessing-and-eda/) | — | 5 notebooks | Cleaning messy data, exploratory analysis, sampling & CLT |
| 03 | [Supervised Learning](03-supervised-learning/) | ✅ | 5 notebooks | Classification, KNN, Naive Bayes, regularization, bias–variance |
| 04 | [Regression](04-regression/) | ✅ | 4 notebooks | Linear & logistic regression, sigmoid, evaluation |
| 05 | [Decision Trees](05-decision-trees/) | ✅ | 1 notebook | Splitting, entropy / Gini, pruning, tree visualization |
| 06 | [Random Forest & Naive Bayes](06-random-forest/) | ✅ | — | Ensembles, bagging, Bayes' theorem |
| 07 | [Hyperparameter Tuning](07-hyperparameter-tuning/) | ✅ | 1 notebook | GridSearchCV, RandomizedSearchCV, cross-validation |
| 08 | [Model Evaluation](08-model-evaluation/) | ✅ | — | Overfitting / underfitting, elbow method, silhouette score |
| 09 | [Unsupervised Learning](09-unsupervised-learning/) | ✅ | 1 notebook | Clustering, K-Means step by step |
| 10 | [Association Rules](10-association-rules/) | ✅ | — | Support, confidence, lift, Apriori, FP-Growth |
| 11 | [Dimensionality Reduction](11-dimensionality-reduction/) | ✅ | — | PCA (worked example), t-SNE, feature selection vs extraction |
| 12 | [Image Classification](12-image-classification/) | — | 5 notebooks | Turning images into features, LR / KNN / DT / RF on images |

**Then:** build something real in [Projects](projects/), and test yourself with the [Practice Questions](practice/).

---

## Projects

| Project | Type | Model | Web app |
|---------|------|-------|:-------:|
| [Wine Quality Analysis](projects/01-wine-quality-analysis/) | Classification | Multiple models compared | — |
| [House Price Prediction](projects/02-house-price-prediction/) | Regression | Linear Regression | Streamlit |
| [Student Performance Prediction](projects/03-student-performance-prediction/) | Classification | Pass / Fail classifier | Streamlit |
| [Surface Crack Detection](projects/04-crack-detection/) | Image classification | Logistic Regression on pixels | Streamlit |

---

## Algorithms Covered

| Algorithm | Where |
|-----------|-------|
| Linear Regression | [04-regression](04-regression/), [projects](projects/02-house-price-prediction/) |
| Logistic Regression | [04-regression](04-regression/), [12-image-classification](12-image-classification/), [crack detection](projects/04-crack-detection/) |
| K-Nearest Neighbours | [03-supervised-learning](03-supervised-learning/), [12-image-classification](12-image-classification/) |
| Naive Bayes | [03-supervised-learning](03-supervised-learning/), [06-random-forest](06-random-forest/) |
| Decision Tree | [05-decision-trees](05-decision-trees/), [12-image-classification](12-image-classification/) |
| Random Forest | [06-random-forest](06-random-forest/), [03-supervised-learning](03-supervised-learning/) |
| K-Means Clustering | [09-unsupervised-learning](09-unsupervised-learning/) |
| Apriori / FP-Growth | [10-association-rules](10-association-rules/) |
| PCA / t-SNE | [11-dimensionality-reduction](11-dimensionality-reduction/) |
| GridSearchCV / RandomizedSearchCV | [07-hyperparameter-tuning](07-hyperparameter-tuning/), [12-image-classification](12-image-classification/) |

---

## Getting Started

```bash
git clone https://github.com/narayann08/ML-algorithms.git
cd ML-algorithms
pip install -r requirements.txt
jupyter notebook
```

Notebooks load their CSV / Excel data straight from this repository's [`datasets/`](datasets/) folder on GitHub, so they run anywhere (locally or in Google Colab) with no extra setup.

Some image datasets are too large for GitHub. See [`datasets/README.md`](datasets/README.md) for where to download them and where to put them.

### Running a Streamlit app

```bash
cd projects/02-house-price-prediction
streamlit run app.py
```

---

## Repository Structure

```
ML-algorithms/
├── 01-introduction/ … 12-image-classification/   # topic folders: slides (PDF) + notebooks
├── projects/          # end-to-end projects, three with Streamlit apps
├── practice/          # theory questions and assignments
├── datasets/          # all CSV / Excel data used by the notebooks
└── requirements.txt
```

## Tech Stack

Python · Jupyter · pandas · NumPy · scikit-learn · SciPy · Matplotlib · Seaborn · OpenCV · Pillow · Streamlit
