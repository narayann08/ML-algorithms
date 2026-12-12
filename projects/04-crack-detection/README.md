# Surface Crack Detection

Classifies surface images as **Crack** or **Not Crack**. Images are resized to 128×128, normalized and flattened, then a Logistic Regression model is trained on the pixels. A Streamlit app lets you upload an image and get a prediction.

- 📓 Notebook: [crack_detection.ipynb](crack_detection.ipynb) · [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/narayann08/ML-algorithms/blob/main/projects/04-crack-detection/crack_detection.ipynb)
- 🤖 Model file: `crack_model.pkl`
- 📊 Data: the *Surface Crack Detection* image dataset (not included because of its size; see [`datasets/README.md`](../../datasets/README.md))

## Run the app

```bash
streamlit run app.py
```

The app uses the already-trained `crack_model.pkl`, so you don't need the dataset just to try it.
