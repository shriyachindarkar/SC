import pandas as pd
import joblib

from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor

# ==========================
# Load Dataset
# ==========================

df = pd.read_csv("data/train.csv")

# ==========================
# Data Cleaning
# ==========================

df["Item_Fat_Content"] = df["Item_Fat_Content"].replace({
    "LF": "Low Fat",
    "low fat": "Low Fat",
    "reg": "Regular"
})

df["Item_Weight"] = df["Item_Weight"].fillna(df["Item_Weight"].median())
df["Outlet_Size"] = df["Outlet_Size"].fillna(df["Outlet_Size"].mode()[0])

df = df.drop("Item_Identifier", axis=1)

# ==========================
# Save Encoders
# ==========================

categorical_columns = [
    "Item_Fat_Content",
    "Item_Type",
    "Outlet_Identifier",
    "Outlet_Size",
    "Outlet_Location_Type",
    "Outlet_Type"
]

encoders = {}

for column in categorical_columns:
    encoder = LabelEncoder()
    df[column] = encoder.fit_transform(df[column])
    encoders[column] = encoder

joblib.dump(encoders, "models/encoders.pkl")

# ==========================
# Features & Target
# ==========================

X = df.drop("Item_Outlet_Sales", axis=1)
y = df["Item_Outlet_Sales"]

# ==========================
# Train/Test Split
# ==========================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# ==========================
# Train Model
# ==========================

model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

joblib.dump(model, "models/product_demand_model.pkl")

print("✅ Model Trained Successfully")
print("✅ Model Saved")
print("✅ Encoders Saved")