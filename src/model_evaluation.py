
import pandas as pd
import joblib
import matplotlib.pyplot as plt
from pathlib import Path
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    ConfusionMatrixDisplay
)

# Project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Load model and dataset
model = joblib.load(BASE_DIR / "models" / "drought_random_forest.pkl")
data = pd.read_csv(BASE_DIR / "dataset" / "drought_ml_dataset.csv")

# Model features
features = [
    "Monsoon_Rainfall_mm",
    "Rainfall_Deviation_Percent",
    "LATITUDE",
    "LONGITUDE"
]

X = data[features]
y = data["Drought_Risk"]

# Same year-based split used during training
train_mask = data["year"] <= 2022
test_mask = data["year"] >= 2023

X_test = X[test_mask]
y_test = y[test_mask]

# Predictions
predictions = model.predict(X_test)

# Evaluation
accuracy = accuracy_score(y_test, predictions)

print("\n===== DROUGHTLENS MODEL EVALUATION =====")
print(f"\nAccuracy: {accuracy * 100:.2f}%")

print("\nClassification Report:")
print(classification_report(y_test, predictions, zero_division=0))

# Create dashboard folder if needed
dashboard_dir = BASE_DIR / "dashboard"
dashboard_dir.mkdir(exist_ok=True)

# Confusion Matrix
cm = confusion_matrix(
    y_test,
    predictions,
    labels=model.classes_
)

display = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=model.classes_
)

display.plot(cmap="Blues", xticks_rotation=45)
plt.title("DroughtLens - Confusion Matrix")
plt.tight_layout()
plt.savefig(dashboard_dir / "confusion_matrix.png", dpi=300)
plt.close()

# Feature Importance
importance = pd.Series(
    model.feature_importances_,
    index=features
).sort_values()

importance.plot(kind="barh", figsize=(8, 5))
plt.title("Random Forest Feature Importance")
plt.xlabel("Importance")
plt.tight_layout()
plt.savefig(dashboard_dir / "feature_importance.png", dpi=300)
plt.close()

print("\nEvaluation charts saved successfully!")
print("1. dashboard/confusion_matrix.png")
print("2. dashboard/feature_importance.png")
