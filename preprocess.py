import nltk
import re
from nltk.corpus import stopwords

nltk.download("stopwords")

stop_words = set(stopwords.words("english"))

# Keep negation words
negation_words = {
    "not",
    "no",
    "never",
    "neither",
    "nor"
}

stop_words = stop_words - negation_words


def clean_text(text):

    text = str(text).lower()

    # Handle common contractions
    text = re.sub(r"don't", "do not", text)
    text = re.sub(r"doesn't", "does not", text)
    text = re.sub(r"didn't", "did not", text)
    text = re.sub(r"isn't", "is not", text)
    text = re.sub(r"wasn't", "was not", text)
    text = re.sub(r"weren't", "were not", text)
    text = re.sub(r"can't", "can not", text)
    text = re.sub(r"couldn't", "could not", text)
    text = re.sub(r"wouldn't", "would not", text)
    text = re.sub(r"shouldn't", "should not", text)
    text = re.sub(r"won't", "will not", text)

    # Remove punctuation
    text = re.sub(r"[^a-zA-Z\s]", " ", text)

    words = text.split()

    # Remove unnecessary stopwords
    words = [
        word for word in words
        if word not in stop_words
    ]

    # Negation handling
    result = []

    for i, word in enumerate(words):

        if word == "not" and i + 1 < len(words):

            next_word = words[i + 1]

            result.append("not_" + next_word)

        elif i > 0 and words[i - 1] == "not":

            continue

        else:
            result.append(word)

    return " ".join(result)