import pandas as pd
import pickle
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestRegressor
from src.preprocess import clean_text

# Load data
df = pd.read_excel("data/train.xlsx")

# Clean column names
df.columns = df.columns.str.lower().str.strip()

print("📊 Available Columns:", df.columns.tolist())

# Detect columns
TEXT_COL = None
EMOTION_COL = None
INTENSITY_COL = None

for col in df.columns:
    if "text" in col or "sentence" in col or "journal" in col:
        TEXT_COL = col
    elif "emotion" in col or "state" in col:
        EMOTION_COL = col
    elif "intensity" in col:
        INTENSITY_COL = col

if not TEXT_COL or not EMOTION_COL or not INTENSITY_COL:
    raise ValueError(f"❌ Column detection failed: {df.columns.tolist()}")

print(f"✅ Using → Text: {TEXT_COL}, Emotion: {EMOTION_COL}, Intensity: {INTENSITY_COL}")

# 🔥 CLEAN DATA (FIXES YOUR ERROR)
df = df[df[TEXT_COL] != TEXT_COL]  # remove duplicate header rows
df = df.dropna(subset=[TEXT_COL, EMOTION_COL, INTENSITY_COL])

# Convert intensity to numeric
df[INTENSITY_COL] = pd.to_numeric(df[INTENSITY_COL], errors='coerce')
df = df.dropna(subset=[INTENSITY_COL])

print("✅ Cleaned Data Sample:")
print(df.head())

# Preprocess text
df["clean_text"] = df[TEXT_COL].apply(clean_text)

# Vectorization
vectorizer = TfidfVectorizer(max_features=5000)
X = vectorizer.fit_transform(df["clean_text"])

# Train models
emotion_model = LogisticRegression(max_iter=1000)
emotion_model.fit(X, df[EMOTION_COL])

intensity_model = RandomForestRegressor()
intensity_model.fit(X, df[INTENSITY_COL])

# Save models
pickle.dump(vectorizer, open("models/vectorizer.pkl", "wb"))
pickle.dump(emotion_model, open("models/emotion_model.pkl", "wb"))
pickle.dump(intensity_model, open("models/intensity_model.pkl", "wb"))

print("🎉 Models trained successfully!")