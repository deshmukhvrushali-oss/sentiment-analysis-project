from flask import Flask, request, render_template_string
import pickle
from preprocess import clean_text

app = Flask(__name__)

with open("model.pkl", "rb") as f:
    model = pickle.load(f)

with open("vectorizer.pkl", "rb") as f:
    vectorizer = pickle.load(f)


HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Sentiment Analysis | NLP</title>

    <style>
        * {
            box-sizing: border-box;
            font-family: Arial, sans-serif;
        }

        body {
            margin: 0;
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            background: linear-gradient(135deg, #667eea, #764ba2);
        }

        .container {
            width: 650px;
            background: white;
            padding: 40px;
            border-radius: 20px;
            box-shadow: 0 15px 40px rgba(0,0,0,0.25);
            text-align: center;
        }

        h1 {
            margin-bottom: 10px;
            color: #333;
        }

        .subtitle {
            color: #777;
            margin-bottom: 30px;
        }

        textarea {
            width: 100%;
            height: 150px;
            padding: 15px;
            border: 2px solid #ddd;
            border-radius: 12px;
            resize: none;
            font-size: 16px;
            outline: none;
        }

        textarea:focus {
            border-color: #667eea;
        }

        button {
            margin-top: 20px;
            padding: 13px 35px;
            border: none;
            border-radius: 10px;
            background: #667eea;
            color: white;
            font-size: 16px;
            cursor: pointer;
        }

        button:hover {
            background: #5568d8;
        }

        .result {
            margin-top: 30px;
            padding: 20px;
            background: #f5f5f5;
            border-radius: 12px;
        }

        .result h2 {
            margin: 0;
            text-transform: capitalize;
        }

        .examples {
            margin-top: 25px;
            color: #666;
            font-size: 14px;
        }
    </style>
</head>

<body>

<div class="container">

    <h1>💬 Sentiment Analysis</h1>

    <p class="subtitle">
        NLP-based Customer Review Sentiment Classification
    </p>

    <form method="POST">

        <textarea
            name="text"
            placeholder="Enter your customer review here..."
            required>{{ text }}</textarea>

        <br>

        <button type="submit">
            Analyze Sentiment
        </button>

    </form>

    {% if result %}

    <div class="result">

        <p>Predicted Sentiment</p>

        <h2>{{ result }}</h2>

    </div>

    {% endif %}

    <div class="examples">
        Examples: Excellent product • Very poor quality • The product is okay
    </div>

</div>

</body>
</html>
"""


@app.route("/", methods=["GET", "POST"])
def home():

    result = ""
    text = ""

    if request.method == "POST":

        text = request.form["text"]

        cleaned_text = clean_text(text)

        transformed_text = vectorizer.transform([cleaned_text])

        prediction = model.predict(transformed_text)[0]

        result = prediction

    return render_template_string(
        HTML,
        result=result,
        text=text
    )


if __name__ == "__main__":
    app.run(debug=True)