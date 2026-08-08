import pandas as pd

# Load dataset
df = pd.read_csv("data.csv")

print("=" * 60)
print("DATASET INFORMATION")
print("=" * 60)

# Total records
print("Total reviews:", len(df))

print("\nColumns:")
print(df.columns.tolist())

# Missing values
print("\nMissing values:")
print(df.isnull().sum())

# Sentiment distribution
print("\nSentiment distribution:")
print(df["sentiment"].value_counts())

# Percentage distribution
print("\nSentiment percentage:")
print(df["sentiment"].value_counts(normalize=True) * 100)

# Duplicate reviews
print("\nDuplicate reviews:", df["review"].duplicated().sum())

# Empty reviews
print("Empty reviews:", df["review"].isna().sum())

# Display samples
print("\n" + "=" * 60)
print("SAMPLE REVIEWS")
print("=" * 60)

print("\nPOSITIVE:")
print(df[df["sentiment"] == "positive"]["review"].head(5).to_string(index=False))

print("\nNEGATIVE:")
print(df[df["sentiment"] == "negative"]["review"].head(5).to_string(index=False))

print("\nNEUTRAL:")
print(df[df["sentiment"] == "neutral"]["review"].head(5).to_string(index=False))

print("\n" + "=" * 60)
print("DATASET CHECK COMPLETED")
print("=" * 60)