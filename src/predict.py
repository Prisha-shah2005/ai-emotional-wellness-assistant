import pickle
from src.preprocess import clean_text
from src.decision_engine import recommend_action

# Load models
vectorizer = pickle.load(open("models/vectorizer.pkl", "rb"))
emotion_model = pickle.load(open("models/emotion_model.pkl", "rb"))
intensity_model = pickle.load(open("models/intensity_model.pkl", "rb"))

def predict(text):
    cleaned = clean_text(text)
    vec = vectorizer.transform([cleaned])

    emotion = emotion_model.predict(vec)[0]
    intensity = intensity_model.predict(vec)[0]

    try:
        intensity = float(intensity)
    except:
        intensity = 0.5

    action, timing = recommend_action(emotion, intensity)

    return {
        "emotion": emotion,
        "intensity": intensity,
        "action": action,
        "timing": timing
    }