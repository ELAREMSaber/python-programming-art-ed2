"""Social media text classification with \texttt{\it \color{codeblue} nltk}, \texttt{\it \color{codeblue} sklearn}, and \texttt{\it \color{codeblue} wordcloud}"""

import re
import pandas as pd
import matplotlib.pyplot as plt
import nltk

from nltk.corpus import stopwords
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report
from wordcloud import WordCloud

# Download the stopword list if needed.
nltk.download("stopwords", quiet=True)

# Create the stopword set once.
stop_words = set(stopwords.words("english"))

# Load the dataset.
url = "https://raw.githubusercontent.com/dD2405/Twitter_Sentiment_Analysis/master/train.csv"
data = pd.read_csv(url)

print(data.head())
data.info()

def clean_text(text):
    """
    Clean a tweet while preserving spaces between words.
    """
    text = str(text)

    # Remove URLs.
    text = re.sub(r"http\S+|www\S+", "", text)

    # Remove user mentions.
    text = re.sub(r"@\w+", "", text)

    # Remove the hashtag symbol but keep the word itself.
    text = re.sub(r"#", "", text)

    # Keep letters and spaces only.
    text = re.sub(r"[^a-zA-Z\s]", "", text)

    # Convert to lowercase.
    text = text.lower()

    # Remove stopwords.
    words = [word for word in text.split() if word not in stop_words]

    return " ".join(words)

# Clean the tweets.
data["cleaned_tweet"] = data["tweet"].apply(clean_text)

# Train/test split.
X_train, X_test, y_train, y_test = train_test_split(
    data["cleaned_tweet"],
    data["label"],
    test_size=0.3,
    random_state=42,
    stratify=data["label"]
)

# TF-IDF features.
vectorizer = TfidfVectorizer(max_features=3000, ngram_range=(1, 2))
X_train_vec = vectorizer.fit_transform(X_train)
X_test_vec = vectorizer.transform(X_test)

# Train the classifier.
model = LogisticRegression(max_iter=1000, class_weight="balanced")
model.fit(X_train_vec, y_train)

# Evaluate the classifier.
predictions = model.predict(X_test_vec)
print(classification_report(y_test, predictions))

# Generate a word cloud for tweets with label 1.
text_label_1 = " ".join(
    text for text in data.loc[data["label"] == 1, "cleaned_tweet"].dropna()
)

wordcloud = WordCloud(
    width=800,
    height=400,
    background_color="black"
).generate(text_label_1)

plt.figure(figsize=(12, 6))
plt.imshow(wordcloud, interpolation="bilinear")
plt.axis("off")
plt.tight_layout()
plt.savefig("twitter_wordcloud.png", dpi=300)
plt.show()
