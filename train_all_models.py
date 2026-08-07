"""
Trains and compares every supported regression algorithm:

Random Forest, XGBoost, LightGBM, CatBoost, Gradient Boosting,
Extra Trees, Decision Tree, Linear Regression.

This is additive to (and does not replace) app/train.py, which still
trains the original single Random Forest model exactly as before.

Usage (from the project root, "Product/"):
    python app/train_all_models.py
"""

from ml.train_pipeline import train_all
import pandas as pd

if __name__ == "__main__":
    print("Training all models... this may take a minute.\n")
    results_df, _ = train_all(save=True)

    pd.set_option("display.width", 120)
    print(results_df.to_string(index=False))

    best = results_df.iloc[0]
    print(f"\n✅ Best performing model: {best['Model']} (R² = {best['R2_Score']:.4f})")
    print("✅ All models saved to models/")
    print("✅ Comparison table saved to models/model_comparison.csv")
