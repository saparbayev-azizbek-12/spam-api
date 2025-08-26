import joblib
from app.schemas import InputData
model = joblib.load('app/models/spam_classifier_model.joblib')
vectorizer = joblib.load('app/models/count_vectorizer.joblib')

def predict(text: InputData):
    message_vector = vectorizer.transform([text])
    prediction = model.predict(message_vector)
    return prediction[0]