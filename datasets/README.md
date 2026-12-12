# Datasets

All tabular data used in this repository lives here, so each file is stored once and shared by every notebook that needs it. Notebooks load these files from their raw GitHub URLs (e.g. `https://raw.githubusercontent.com/narayann08/ML-algorithms/main/datasets/wine_quality.csv`), which is why they also work in Google Colab.

## Included

| File | Used in | Description |
|------|---------|-------------|
| `wine_quality.csv` | [02-data-preprocessing-and-eda](../02-data-preprocessing-and-eda/), [04-regression](../04-regression/), [Wine Quality project](../projects/01-wine-quality-analysis/) | Physicochemical properties of wines with a quality score |
| `students_performance.csv` | [02-data-preprocessing-and-eda](../02-data-preprocessing-and-eda/), [Student Performance project](../projects/03-student-performance-prediction/) | Student demographics and math / reading / writing scores |
| `house_price_india.csv` | [House Price project](../projects/02-house-price-prediction/) | House features and sale prices |
| `sales_data_2.xlsx`, `sales_data_3.xlsx`, `sales_data_4.xlsx` | [Data cleaning notebook](../02-data-preprocessing-and-eda/) | Messy sales records for cleaning practice |
| `customers_details.xlsx`, `hospital_data.xlsx`, `medicine_data.xlsx`, `invoices.xlsx` | [Data cleaning notebook](../02-data-preprocessing-and-eda/) | More real-world style messy data |

Datasets such as **Iris**, **Titanic**, **Tips** and **Penguins** load directly with `seaborn.load_dataset(...)`, so they need no download.

## Download separately (too large for GitHub)

| Folder to create | Used in | Expected layout |
|------------------|---------|-----------------|
| `datasets/Fruits/` | [12-image-classification](../12-image-classification/) | `train/Apple_train/`, `train/Mango_train/`, `test/Apple_test/`, `test/Mango_test/` (apple and mango images, e.g. from the *Fruits-360* dataset) |
| `datasets/crack-images/` | [Crack Detection project](../projects/04-crack-detection/) | `Positive/` and `Negative/` image folders (the *Surface Crack Detection* dataset on Kaggle) |
| `datasets/PetImages/` | [04-regression / logistic_regression_titanic](../04-regression/) | `Cat/` and `Dog/` image folders (the Microsoft *Cats vs Dogs* dataset) |

These folders are in `.gitignore`, so they won't be committed by accident.
