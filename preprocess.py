import re
from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS


# Keep negation words because they can reverse a review's meaning.
NEGATION_WORDS = {"not", "no", "never", "neither", "nor"}
STOP_WORDS = set(ENGLISH_STOP_WORDS) - NEGATION_WORDS

CONTRACTIONS = {
    "don't": "do not",
    "doesn't": "does not",
    "didn't": "did not",
    "isn't": "is not",
    "wasn't": "was not",
    "weren't": "were not",
    "can't": "can not",
    "couldn't": "could not",
    "wouldn't": "would not",
    "shouldn't": "should not",
    "won't": "will not",
}


def clean_text(text: str) -> str:
    """Normalize review text while retaining simple negation signals."""
    text = str(text).lower()
    for contraction, expanded in CONTRACTIONS.items():
        text = re.sub(r"\b" + re.escape(contraction) + r"\b", expanded, text)

    text = re.sub(r"[^a-z\s]", " ", text)
    words = [word for word in text.split() if word not in STOP_WORDS]

    result = []
    index = 0
    while index < len(words):
        word = words[index]
        if word == "not" and index + 1 < len(words):
            result.append("not_" + words[index + 1])
            index += 2
            continue
        result.append(word)
        index += 1

    return " ".join(result)
