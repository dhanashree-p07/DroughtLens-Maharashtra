
import pandas as pd
import shap
import joblib
import matplotlib.pyplot as plt

# Load trained Random Forest model
model = joblib.load("models/drought_random_forest.pkl")

# Load dataset
data = pd.read_csv("dataset/drought_ml_dataset.csv")

# Select model features
features = [
    "Monsoon_Rainfall_mm",
    "Rainfall_Deviation_Percent",
    "LATITUDE",
    "LONGITUDE"
]

X = data[features]

# Explain model predictions
explainer = shap.TreeExplainer(model)
shap_values = explainer.shap_values(X)

# Feature importance plot
shap.summary_plot(shap_values, X, show=False)

plt.title("DroughtLens - SHAP Feature Importance")
plt.tight_layout()
plt.savefig("dashboard/shap_summary.png", dpi=300)
plt.close()

print("SHAP explanation generated successfully!")
print("Saved at dashboard/shap_summary.png")
