import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer

from sklearn.linear_model import LogisticRegression

import pickle

data = pd.read_csv("dataset.csv")

X = data["question"]

y = data["intent"]

vectorizer = TfidfVectorizer()

X_vectorized = vectorizer.fit_transform(X)

model = LogisticRegression()

model.fit(X_vectorized, y)

pickle.dump(
    model,
    open("model/intent_model.pkl", "wb")
)

pickle.dump(
    vectorizer,
    open("model/vectorizer.pkl", "wb")
)

print("Training Complete")