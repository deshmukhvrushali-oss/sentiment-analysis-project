import csv
import random

random.seed(42)

positive_reviews = [
    "I love this product",
    "This product is amazing",
    "Excellent product quality",
    "Very happy with my purchase",
    "The product works perfectly",
    "I am completely satisfied",
    "Great product and great quality",
    "Really impressed with this product",
    "This is one of my best purchases",
    "The quality is excellent",
    "Amazing experience",
    "I would definitely recommend this product",
    "The product exceeded my expectations",
    "Very useful and reliable product",
    "I am happy with the performance",
    "The product is worth the money",
    "Fantastic quality",
    "Very good product",
    "The product works really well",
    "I am satisfied with the purchase",
    "Excellent performance",
    "The design is beautiful",
    "The product feels premium",
    "I received exactly what I expected",
    "Very impressive product",
    "The service was excellent",
    "Delivery was fast and smooth",
    "Packaging was excellent",
    "Customer service was very helpful",
    "The product arrived in perfect condition",
    "I will definitely buy this again",
    "This is a great purchase",
    "The product is reliable",
    "The performance is excellent",
    "I really like this product",
    "Everything works as expected",
    "The quality is better than expected",
    "Very satisfied with the overall experience",
    "The product is convenient and easy to use",
    "Excellent value for money",
    "I am very pleased with this purchase",
    "The product looks great",
    "The product feels durable",
    "Very comfortable to use",
    "The instructions were easy to follow",
    "The product solved my problem",
    "I had a wonderful experience",
    "This product is highly recommended",
    "I am impressed by the quality",
    "Absolutely worth buying"
]

negative_reviews = [
    "I hate this product",
    "Very bad product",
    "Terrible experience",
    "Worst purchase ever",
    "I am very disappointed",
    "The product is completely useless",
    "Poor quality product",
    "The product stopped working",
    "Very poor performance",
    "I regret buying this",
    "This product is a waste of money",
    "The quality is terrible",
    "I would not recommend this product",
    "Very disappointing experience",
    "The product does not work properly",
    "I received a damaged product",
    "The product broke after a few days",
    "Very bad quality",
    "The performance is horrible",
    "I am not satisfied with this product",
    "The product is unreliable",
    "The design is poor",
    "The product feels cheap",
    "The product did not meet my expectations",
    "Completely disappointed with the purchase",
    "Customer service was terrible",
    "Delivery was extremely late",
    "The packaging was damaged",
    "The product arrived broken",
    "I received the wrong product",
    "The seller was not helpful",
    "The product has many problems",
    "Very frustrating experience",
    "I will never buy this again",
    "The product is overpriced",
    "The quality is much worse than expected",
    "The product stopped working quickly",
    "Very unhappy with the purchase",
    "The product is difficult to use",
    "The instructions were confusing",
    "The product does not provide good performance",
    "I had a horrible experience",
    "This was a bad purchase",
    "The product is not worth the money",
    "Extremely poor service",
    "The item was defective",
    "The product looks cheap",
    "I am unhappy with the quality",
    "This product caused many problems",
    "Definitely not recommended"
]

neutral_reviews = [
    "The product is okay",
    "It is an average product",
    "The product is fine",
    "Nothing special about this product",
    "The quality is average",
    "It works as expected",
    "The product is neither good nor bad",
    "It is an ordinary product",
    "The experience was okay",
    "The product is acceptable",
    "The quality is decent",
    "It does the basic job",
    "The product is usable",
    "The performance is average",
    "The product is fairly standard",
    "I have mixed feelings about it",
    "It is just okay",
    "The product met some expectations",
    "The product has average performance",
    "The experience was normal",
    "The product is neither impressive nor disappointing",
    "It works but nothing more",
    "The quality could be better",
    "The product is reasonable",
    "The service was okay",
    "The delivery was normal",
    "The packaging was acceptable",
    "The product arrived on time",
    "The product looks ordinary",
    "The performance is satisfactory",
    "It is a basic product",
    "The product is usable for everyday needs",
    "The experience was neither good nor bad",
    "The product has both advantages and disadvantages",
    "The quality is satisfactory",
    "It works most of the time",
    "The product is fairly decent",
    "I expected something similar",
    "The product is average for its price",
    "The service was neither good nor bad",
    "The product is okay for occasional use",
    "The performance is not exceptional",
    "The product is acceptable for the price",
    "The experience was ordinary",
    "The product is functional",
    "The product has standard features",
    "The quality is normal",
    "The product is neither impressive nor poor",
    "It performs basic functions",
    "Overall the product is average"
]


def create_variations(review):
    """
    Create small natural variations of the original review.
    """
    variations = [
        review,
        review + ".",
        "Overall, " + review.lower(),
        "Honestly, " + review.lower(),
        "In my experience, " + review.lower(),
        "I think " + review.lower(),
        "For me, " + review.lower(),
        "Personally, " + review.lower(),
        "After using it, " + review.lower(),
        "Based on my experience, " + review.lower()
    ]

    return variations


data = []

# Generate balanced dataset
for sentiment, reviews in [
    ("positive", positive_reviews),
    ("negative", negative_reviews),
    ("neutral", neutral_reviews)
]:
    for review in reviews:
        for variation in create_variations(review):
            data.append((variation, sentiment))


# Shuffle dataset
random.shuffle(data)

# Make sure all classes have equal number of records
positive_data = [row for row in data if row[1] == "positive"]
negative_data = [row for row in data if row[1] == "negative"]
neutral_data = [row for row in data if row[1] == "neutral"]

minimum = min(
    len(positive_data),
    len(negative_data),
    len(neutral_data)
)

positive_data = positive_data[:minimum]
negative_data = negative_data[:minimum]
neutral_data = neutral_data[:minimum]

final_data = positive_data + negative_data + neutral_data

random.shuffle(final_data)


# Save CSV
with open("data.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)

    writer.writerow(["review", "sentiment"])

    for review, sentiment in final_data:
        writer.writerow([review, sentiment])


print("=" * 50)
print("DATASET CREATED SUCCESSFULLY")
print("=" * 50)
print(f"Total reviews : {len(final_data)}")
print(f"Positive      : {len(positive_data)}")
print(f"Negative      : {len(negative_data)}")
print(f"Neutral       : {len(neutral_data)}")
print("=" * 50)
print("File created: data.csv")