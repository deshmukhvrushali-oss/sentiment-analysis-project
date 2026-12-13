from flask import Flask, request, render_template_string
import pickle
from pathlib import Path

from preprocess import clean_text

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "model.pkl"
VECTORIZER_PATH = BASE_DIR / "vectorizer.pkl"

if not MODEL_PATH.is_file() or not VECTORIZER_PATH.is_file():
    raise FileNotFoundError(
        "Model files are missing. Run 'python train.py' before starting the app."
    )

with MODEL_PATH.open("rb") as file:
    model = pickle.load(file)
with VECTORIZER_PATH.open("rb") as file:
    vectorizer = pickle.load(file)

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Sentiment Analysis | NLP</title>
    <style>
        * { box-sizing: border-box; font-family: Arial, sans-serif; }
        body { margin: 0; min-height: 100vh; display: grid; place-items: center;
               background: linear-gradient(135deg, #667eea, #764ba2); padding: 20px; }
        .container { width: min(650px, 100%); background: white; padding: 36px;
                     border-radius: 20px; box-shadow: 0 15px 40px #0003; text-align: center; }
        h1 { color: #333; margin-bottom: 8px; }
        .subtitle { color: #777; margin-bottom: 26px; }
        textarea { width: 100%; min-height: 150px; padding: 15px; border: 2px solid #ddd;
                   border-radius: 12px; resize: vertical; font-size: 16px; }
        button { margin-top: 18px; padding: 13px 35px; border: 0; border-radius: 10px;
                 background: #667eea; color: white; font-size: 16px; cursor: pointer; }
        .result { margin-top: 25px; padding: 20px; background: #f5f5f5; border-radius: 12px; }
        .error { color: #b00020; margin-top: 12px; }
        .examples { margin-top: 22px; color: #666; font-size: 14px; }
    </style>
</head>
<body>
<div class="container">
    <h1>💬 Sentiment Analysis</h1>
    <p class="subtitle">NLP-based customer review sentiment classification</p>
    <form method="POST">
        <textarea name="text" placeholder="Enter a customer review..." required>{{ text }}</textarea>
        <br><button type="submit">Analyze Sentiment</button>
    </form>
    {% if error %}<p class="error">{{ error }}</p>{% endif %}
    {% if result %}<div class="result"><p>Predicted sentiment</p><h2>{{ result|capitalize }}</h2></div>{% endif %}
    <div class="examples">Try: “Excellent product” • “Very poor quality” • “The product is okay”</div>
</div>
</body>
</html>
"""


@app.route("/", methods=["GET", "POST"])
def home():
    result = ""
    text = ""
    error = ""

    if request.method == "POST":
        text = request.form.get("text", "").strip()
        if not text:
            error = "Please enter a review before analyzing."
        else:
            cleaned_text = clean_text(text)
            if not cleaned_text:
                error = "Please enter a review containing meaningful words."
            else:
                transformed = vectorizer.transform([cleaned_text])
                result = str(model.predict(transformed)[0])

    return render_template_string(HTML, result=result, text=text, error=error)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
