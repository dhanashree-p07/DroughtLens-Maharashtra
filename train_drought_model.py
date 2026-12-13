
import pandas as pd
import joblib

from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

# Load dataset
df = pd.read_csv("dataset/drought_ml_dataset.csv")

# Features and target
features = [
    "Monsoon_Rainfall_mm",
    "Rainfall_Deviation_Percent",
    "LATITUDE",
    "LONGITUDE"
]

X = df[features]
y = df["Drought_Risk"]

# Use earlier years for training and later years for testing
X_train = X[df["year"] <= 2022]
X_test = X[df["year"] >= 2023]

y_train = y[df["year"] <= 2022]
y_test = y[df["year"] >= 2023]

print("Training observations:", len(X_train))
print("Testing observations:", len(X_test))

# Create Random Forest model
model = RandomForestClassifier(
    n_estimators=100,
    max_depth=12,
    random_state=42,
    class_weight="balanced"
)

# Train
model.fit(X_train, y_train)

# Predict
y_pred = model.predict(X_test)

# Evaluate
accuracy = accuracy_score(y_test, y_pred)

print("\nMODEL ACCURACY:", round(accuracy * 100, 2), "%")

print("\nCLASSIFICATION REPORT:")
print(classification_report(y_test, y_pred, zero_division=0))

print("\nCONFUSION MATRIX:")
print(confusion_matrix(
    y_test,
    y_pred,
    labels=["Low", "Moderate", "High", "Severe"]
))

# Save trained model
joblib.dump(model, "models/drought_random_forest.pkl")

print("\nMODEL SAVED SUCCESSFULLY!")
