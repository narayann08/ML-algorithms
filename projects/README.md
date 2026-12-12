# Projects

End-to-end projects that bring the modules together: load data → explore → preprocess → train → evaluate → save the model → serve it in a web app.

| Project | Problem | Highlights |
|---------|---------|------------|
| [01 · Wine Quality Analysis](01-wine-quality-analysis/) | Predict wine quality from its chemistry | Full EDA and model comparison |
| [02 · House Price Prediction](02-house-price-prediction/) | Predict house prices in India | Linear Regression + Streamlit app |
| [03 · Student Performance Prediction](03-student-performance-prediction/) | Predict pass / fail from scores | Classifier + Streamlit app |
| [04 · Surface Crack Detection](04-crack-detection/) | Detect cracks in surface images | Image classification + Streamlit app |

## Running a web app

```bash
pip install -r ../requirements.txt
cd 02-house-price-prediction
streamlit run app.py
```

Each app loads its trained model (`.pkl`) from its own folder.
