# ML Practical — Semester 6

A collection of Machine Learning practicals covering data cleaning, regression, classification, clustering, image classification, statistics, EDA, and assignments — organized by topic.

---

## Folder Structure

```
.
├── 01_data_cleaning/
│   ├── sales_data_cleaning.ipynb        # Data wrangling on real-world Excel datasets
│   └── data/
│       ├── sales_data_2.xlsx
│       ├── sales_data_3.xlsx
│       ├── sales_data_4.xlsx
│       ├── customers_details.xlsx
│       ├── hospital_data.xlsx
│       ├── medicine_data.xlsx
│       └── invoices.xlsx
│
├── 02_regression/
│   ├── linear_regression_wine_quality.ipynb       # Linear Regression on Wine Quality dataset
│   ├── logistic_regression_titanic.ipynb          # Binary Logistic Regression on Titanic
│   ├── logistic_regression_iris_binary.ipynb      # Logistic Regression on Iris (final version)
│   ├── logistic_regression_iris_full.ipynb        # Logistic Regression on Iris (extended version)
│   └── data/
│       └── wine_quality.csv
│
├── 03_classification/
│   ├── knn_iris.ipynb                     # K-Nearest Neighbours on Iris
│   ├── knn_titanic_comparison.ipynb       # KNN, LR, Random Forest comparison on Titanic
│   ├── decision_tree_iris.ipynb           # Decision Tree with visualization on Iris
│   ├── naive_bayes_iris.ipynb             # Gaussian Naive Bayes on Iris
│   ├── model_comparison_iris.ipynb        # KNN vs LR vs DT comparison on Iris
│   ├── bias_variance_tradeoff.ipynb       # Bias-Variance tradeoff demo with KNN
│   └── hyperparameter_search_iris.ipynb   # GridSearchCV / RandomizedSearchCV on Iris
│
├── 04_clustering/
│   └── kmeans_clustering.ipynb            # K-Means on synthetic data + Iris dataset
│
├── 05_image_classification/
│   ├── fruit_classification_lr_knn_dt_rf.ipynb    # LR, KNN, DT, RF + GridSearch on Fruits
│   ├── fruit_classification_knn.ipynb             # KNN on raw Fruit image features
│   ├── fruit_classification_lr_from_zip.ipynb     # LR on Fruits (loaded from zip archive)
│   ├── fruit_classification_lr_cv2.ipynb          # LR + RandomizedSearchCV on Fruits (cv2)
│   ├── fruit_classification_lr_randomsearch.ipynb # LR + GridSearch/RandomSearch on Fruits
│   └── Fruits/
│       ├── train/  (Apple_train/, Mango_train/)
│       └── test/   (Apple_test/,  Mango_test/)
│
├── 06_statistics/
│   └── sampling_regression_tips.ipynb     # Random sampling, CLT, Linear Regression on Tips dataset
│
├── 07_assignments/
│   ├── assignment_1_wine_quality/
│   │   ├── assignment_1_wine_quality.ipynb  # Full Wine Quality classification analysis
│   │   └── data/wine_quality.csv
│   │
│   ├── assignment_2_house_price/
│   │   ├── assignment_2_house_price.ipynb   # House Price Prediction (Linear Regression)
│   │   ├── app.py                           # Streamlit web app
│   │   ├── house_price_model.pkl
│   │   ├── scaler.pkl
│   │   └── data/house_price_india.csv
│   │
│   ├── assignment_2_student_performance/
│   │   ├── assignment_2_student_performance.ipynb  # Student Pass/Fail Prediction
│   │   ├── app.py                                  # Streamlit web app
│   │   ├── student_model.pkl
│   │   ├── scaler.pkl
│   │   └── data/students_performance.csv
│   │
│   └── assignment_3_image_classification/
│       ├── assignment_3_image_classification.ipynb  # Crack Image Detection (LR on images)
│       ├── app.py                                   # Streamlit web app
│       └── crack_model.pkl
│
├── 08_eda/
│   ├── eda_wine_quality.ipynb                    # EDA on Wine Quality dataset
│   ├── eda_student_performance.ipynb             # EDA on student dataset
│   └── eda_student_performance_questions.ipynb   # Structured Q&A EDA on StudentsPerformance
│
├── _scratch/                   # Archive of scratch files and duplicates (not for review)
└── README.md
```

---

## Tech Stack

- **Python 3.x**
- **scikit-learn** — ML models, GridSearchCV, RandomizedSearchCV
- **pandas / numpy** — data manipulation
- **matplotlib / seaborn** — visualization
- **OpenCV (cv2)** — image processing
- **Streamlit** — web apps for model deployment
- **Jupyter Notebook** — all practicals

---

## Running the Streamlit Apps

Each assignment subfolder contains an `app.py`. To run:

```bash
cd 07_assignments/assignment_2_house_price
streamlit run app.py
```

> Ensure the `.pkl` model files are present in the same directory before running.

---

## Algorithms Covered

| Algorithm | Location |
|---|---|
| Linear Regression | `02_regression/`, `07_assignments/` |
| Logistic Regression | `02_regression/`, `05_image_classification/` |
| K-Nearest Neighbours (KNN) | `03_classification/`, `05_image_classification/` |
| Decision Tree | `03_classification/`, `05_image_classification/` |
| Random Forest | `03_classification/`, `05_image_classification/` |
| Gaussian Naive Bayes | `03_classification/` |
| K-Means Clustering | `04_clustering/` |
| GridSearchCV / RandomizedSearchCV | `03_classification/`, `05_image_classification/` |
| Bias-Variance Analysis | `03_classification/` |
| Image Classification (CV2 + sklearn) | `05_image_classification/`, `07_assignments/` |
| Sampling Theory / CLT | `06_statistics/` |
