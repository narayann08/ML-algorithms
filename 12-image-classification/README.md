# 12 · Image Classification with Classical ML

Applying the algorithms from earlier modules to images: resize, flatten pixels into features, then train scikit-learn models to tell apples from mangoes.

## Notebooks

| Notebook | What it covers |
|----------|----------------|
| [01_fruits_knn.ipynb](01_fruits_knn.ipynb) | KNN on raw pixel features |
| [02_fruits_logistic_regression_cv2.ipynb](02_fruits_logistic_regression_cv2.ipynb) | Logistic Regression with OpenCV preprocessing + RandomizedSearchCV |
| [03_fruits_logistic_regression_from_zip.ipynb](03_fruits_logistic_regression_from_zip.ipynb) | Loading images straight from a zip archive |
| [04_fruits_lr_grid_random_search.ipynb](04_fruits_lr_grid_random_search.ipynb) | Tuning Logistic Regression with Grid and Random search |
| [05_fruits_lr_knn_dt_rf_comparison.ipynb](05_fruits_lr_knn_dt_rf_comparison.ipynb) | Comparing LR, KNN, Decision Tree and Random Forest |

## Data
These notebooks need the **Fruits** image dataset, which is too large for GitHub. See [`datasets/README.md`](../datasets/README.md) for how to set it up. Notebooks 03 and 04 read `Fruits.zip` from their own folder.

## Next
➡️ [Projects](../projects/)
