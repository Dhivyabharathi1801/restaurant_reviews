import pandas as pd
import matplotlib.pyplot as plt
import re
from collections import Counter

# Load dataset
df = pd.read_csv("restaurant_reviews.csv")

print("Dataset Preview:")
print(df.head())

# -----------------------------
# Text Cleaning Function
# -----------------------------
def clean_text(text):
    text = text.lower()
    text = re.sub(r"[^a-z\s]", "", text)
    return text.split()

# -----------------------------
# Separate Positive & Negative Reviews
# -----------------------------
positive_reviews = df[df["rating"] >= 4]["review_text"]
negative_reviews = df[df["rating"] <= 2]["review_text"]

positive_words = []
negative_words = []

for review in positive_reviews:
    positive_words.extend(clean_text(review))

for review in negative_reviews:
    negative_words.extend(clean_text(review))

# -----------------------------
# Most Common Keywords
# -----------------------------
positive_common = Counter(positive_words).most_common(10)
negative_common = Counter(negative_words).most_common(10)

print("\nMost Common Positive Keywords:")
print(positive_common)

print("\nMost Common Negative Keywords:")
print(negative_common)

# -----------------------------
# Review Length Analysis
# -----------------------------
df["review_length"] = df["review_text"].apply(lambda x: len(x.split()))

average_length = df["review_length"].mean()
print("\nAverage Review Length:", round(average_length, 2))

# -----------------------------
# Relationship: Review Length vs Rating
# -----------------------------
plt.figure(figsize=(8,5))
plt.scatter(df["rating"], df["review_length"], color="#60a5fa")
plt.title("Review Length vs Rating")
plt.xlabel("Rating")
plt.ylabel("Review Length (words)")
plt.grid(True)
plt.show()