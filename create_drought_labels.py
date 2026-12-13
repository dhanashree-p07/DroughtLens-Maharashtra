
import pandas as pd

# Load rainfall deviation data
df = pd.read_csv(
    "dataset/maharashtra_rainfall_deviation.csv"
)

# Assign drought risk labels
def classify_drought(deviation):

    if deviation > -10:
        return "Low"

    elif deviation > -20:
        return "Moderate"

    elif deviation > -30:
        return "High"

    else:
        return "Severe"

df["Drought_Risk"] = df[
    "Rainfall_Deviation_Percent"
].apply(classify_drought)

# Save labelled dataset
df.to_csv(
    "dataset/maharashtra_drought_labels.csv",
    index=False
)

print("DROUGHT LABELS CREATED SUCCESSFULLY!")
print(df[[
    "Year",
    "Rainfall_Deviation_Percent",
    "Drought_Risk"
]])

print("\nRisk distribution:")
print(df["Drought_Risk"].value_counts())

