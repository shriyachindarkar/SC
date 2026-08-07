"""
Model-agnostic prediction helper.

app/utils.py's predict() still exists and still always uses the
original Random Forest model -- kept as-is for backward compatibility.
This module adds the ability to predict with *any* selected model, and
times the inference call for the Model Comparison page / UI.
"""

import time

import pandas as pd

from constants import FEATURE_COLUMNS


def build_feature_frame(features: dict) -> pd.DataFrame:
    """Builds a single-row DataFrame in the exact column order the
    models were trained on, regardless of dict insertion order."""
    ordered = {col: features[col] for col in FEATURE_COLUMNS}
    return pd.DataFrame([ordered])


def predict_with(model, features: dict):
    """
    Runs a prediction with the given fitted model.

    Returns (prediction: float, predict_time_ms: float)
    """
    df = build_feature_frame(features)

    start = time.perf_counter()
    prediction = model.predict(df)[0]
    elapsed_ms = (time.perf_counter() - start) * 1000

    return float(prediction), elapsed_ms
