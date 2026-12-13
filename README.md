# Customer Review Sentiment Analysis

A beginner-friendly NLP project that classifies a customer review as **positive**, **negative**, or **neutral** using TF-IDF features and Logistic Regression.

## Features

- Text preprocessing with negation handling (for example, “not good”).
- TF-IDF word and bigram features.
- Logistic Regression classification.
- Flask web interface for entering a review and viewing the prediction.
- Training script that evaluates the model and saves the trained model/vectorizer.

## Tech Stack

Python, pandas, scikit-learn, Flask, TF-IDF, Logistic Regression.

## Dataset

The repository includes `data.csv` with `review` and `sentiment` columns. Inspect the data and its class distribution before training. If the dataset was generated for demonstration, describe it as synthetic/demo data and do not claim production-level generalization.

## Setup

```bash
python -m venv .venv
```

Windows:
```powershell
.venv\\Scripts\\Activate.ps1
```

macOS/Linux:
```bash
source .venv/bin/activate
```

Install dependencies and train:

```bash
pip install -r requirements.txt
python check_dataset.py
python train.py
```

Start the Flask app:

```bash
python app.py
```

Open `http://127.0.0.1:5000` in your browser.

## Project Files

- `data.csv` — review dataset
- `preprocess.py` — text cleaning and negation handling
- `train.py` — train/test split, TF-IDF, Logistic Regression, evaluation, and model saving
- `model.pkl`, `vectorizer.pkl` — generated model artifacts
- `app.py` — Flask user interface
- `check_dataset.py` — dataset inspection
- `test.py` — terminal prediction utility

## Important Notes

- Run `python train.py` again whenever preprocessing or training code changes; the saved model and vectorizer must be generated using the same preprocessing pipeline.
- Accuracy depends on dataset quality, size, balance, and representativeness. Do not claim a high accuracy without reporting a fresh held-out evaluation.
- Pickle files should only be loaded from trusted sources.
- This is an educational demonstration, not a production moderation or customer-decision system.

## Author

Vrushali Tushar Deshmukh — BE, Artificial Intelligence & Machine Learning.
