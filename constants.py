import os

# ==========================================
# PATHS
# ==========================================

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATA_PATH = os.path.join(BASE_DIR, "data", "train.csv")
MODEL_DIR = os.path.join(BASE_DIR, "models")

ENCODER_PATH = os.path.join(MODEL_DIR, "encoders.pkl")

# Original Random Forest artifact -- kept for backward compatibility with
# app/utils.py and any external references to this exact filename.
LEGACY_RF_MODEL_PATH = os.path.join(MODEL_DIR, "product_demand_model.pkl")

# Output of the multi-model training pipeline.
COMPARISON_RESULTS_PATH = os.path.join(MODEL_DIR, "model_comparison.csv")
BEST_MODEL_INFO_PATH = os.path.join(MODEL_DIR, "best_model.json")

# ==========================================
# FEATURES
# ==========================================

CATEGORICAL_COLUMNS = [
    "Item_Fat_Content",
    "Item_Type",
    "Outlet_Identifier",
    "Outlet_Size",
    "Outlet_Location_Type",
    "Outlet_Type",
]

TARGET_COLUMN = "Item_Outlet_Sales"

# Order matters -- must match the order features are assembled in app/app.py
FEATURE_COLUMNS = [
    "Item_Weight",
    "Item_Fat_Content",
    "Item_Visibility",
    "Item_Type",
    "Item_MRP",
    "Outlet_Identifier",
    "Outlet_Establishment_Year",
    "Outlet_Size",
    "Outlet_Location_Type",
    "Outlet_Type",
]

FEATURE_DISPLAY_NAMES = [
    "Weight",
    "Fat",
    "Visibility",
    "Type",
    "MRP",
    "Outlet",
    "Year",
    "Size",
    "Location",
    "Store Type",
]

RANDOM_STATE = 42
