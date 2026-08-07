"""
Loads trained models + comparison metrics for the Streamlit app, with
caching so repeated reruns of the app don't hit disk / re-deserialize.

Falls back gracefully to the original single Random Forest model if
app/train_all_models.py has not been run yet, so the app never breaks.
"""

import os
import json

import joblib
import pandas as pd
import streamlit as st

from constants import (
    MODEL_DIR,
    ENCODER_PATH,
    LEGACY_RF_MODEL_PATH,
    COMPARISON_RESULTS_PATH,
    BEST_MODEL_INFO_PATH,
)
from ml.registry import available_registry


@st.cache_resource(show_spinner=False)
def load_encoders():
    return joblib.load(ENCODER_PATH)


@st.cache_resource(show_spinner=False)
def load_all_models():
    """
    Returns an ordered dict: {display_label: fitted_model}.

    Includes every model in models/ that matches the registry naming
    convention. Always guarantees "Random Forest" is present (loading
    the legacy path) even if the multi-model pipeline hasn't run yet.
    """
    models = {}
    registry = available_registry()

    for key, cfg in registry.items():
        path = os.path.join(MODEL_DIR, cfg["filename"])
        if os.path.exists(path):
            try:
                models[cfg["label"]] = joblib.load(path)
            except Exception:
                continue

    if "Random Forest" not in models and os.path.exists(LEGACY_RF_MODEL_PATH):
        models["Random Forest"] = joblib.load(LEGACY_RF_MODEL_PATH)

    return models


@st.cache_data(show_spinner=False)
def load_comparison_results():
    """
    Returns the model comparison DataFrame, or None if
    app/train_all_models.py hasn't been run yet.
    """
    if not os.path.exists(COMPARISON_RESULTS_PATH):
        return None
    try:
        return pd.read_csv(COMPARISON_RESULTS_PATH)
    except Exception:
        return None


@st.cache_data(show_spinner=False)
def load_best_model_info():
    if not os.path.exists(BEST_MODEL_INFO_PATH):
        return None
    try:
        with open(BEST_MODEL_INFO_PATH, "r") as f:
            return json.load(f)
    except Exception:
        return None


def get_best_model_label(available_models):
    """
    Picks the best model label that is both recorded as "best" and
    actually loaded/available. Falls back to Random Forest, then to
    whichever model happens to be available.
    """
    info = load_best_model_info()

    if info and info.get("best_model_label") in available_models:
        return info["best_model_label"]

    if "Random Forest" in available_models:
        return "Random Forest"

    if available_models:
        return next(iter(available_models))

    return None


def comparison_available():
    return os.path.exists(COMPARISON_RESULTS_PATH)
