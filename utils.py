import os
import joblib
import pandas as pd

# ===========================
# Get Project Root
# ===========================

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

MODEL_PATH = os.path.join(BASE_DIR, "models", "product_demand_model.pkl")
ENCODER_PATH = os.path.join(BASE_DIR, "models", "encoders.pkl")

# ===========================
# Load Model
# ===========================

model = joblib.load(MODEL_PATH)
encoders = joblib.load(ENCODER_PATH)

# ===========================
# Prediction
# ===========================

def predict(features):
    df = pd.DataFrame([features])
    return model.predict(df)[0]

# ===========================
# Demand Level
# ===========================

def demand_level(prediction):

    if prediction < 1500:
        return "Low"

    elif prediction < 3000:
        return "Medium"

    return "High"