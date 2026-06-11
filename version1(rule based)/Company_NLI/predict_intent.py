import pickle

model = pickle.load(
    open("model/intent_model.pkl", "rb")
)

vectorizer = pickle.load(
    open("model/vectorizer.pkl", "rb")
)

def predict_intent(question):

    X = vectorizer.transform([question])

    intent = model.predict(X)[0]

    return intent