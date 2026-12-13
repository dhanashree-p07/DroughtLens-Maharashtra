
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = (
    BASE_DIR / "dataset" /
    "beed_agricultural_hotspots_2025.csv"
)

OUTPUT_FILE = (
    BASE_DIR / "dataset" /
    "beed_agricultural_alerts_2025.csv"
)

df = pd.read_csv(INPUT_FILE)

alerts = []

for _, row in df.iterrows():

    rainfall = row["Rainfall_Deviation_Percent"]
    ndvi = row["Average_NDVI"]

    location = (
        f"{row['LATITUDE']}, {row['LONGITUDE']}"
    )

    common = {
        "Latitude": row["LATITUDE"],
        "Longitude": row["LONGITUDE"],
        "Location": location,
        "Rainfall_Deviation_Percent": rainfall,
        "Average_NDVI": ndvi
    }

    # Combined agricultural stress
    if rainfall <= -10 and ndvi < 0.40:

        alerts.append({
            **common,
            "Alert_Type": "Combined Agricultural Stress",
            "Severity": "High",
            "Reason": "Rainfall deficit and low vegetation greenness detected.",
            "Suggested_Solution": (
                "Inspect crop condition, check soil moisture, "
                "review irrigation availability and consult "
                "a local agricultural officer."
            )
        })

    else:

        # Rainfall deficit
        if rainfall <= -20:

            alerts.append({
                **common,
                "Alert_Type": "Rainfall Deficit",
                "Severity": "High",
                "Reason": "Rainfall is substantially below the historical baseline.",
                "Suggested_Solution": (
                    "Check soil moisture, review water storage "
                    "and irrigation availability, and seek "
                    "local water-management advice."
                )
            })

        elif rainfall <= -10:

            alerts.append({
                **common,
                "Alert_Type": "Rainfall Deficit",
                "Severity": "Moderate",
                "Reason": "Rainfall is below the historical baseline.",
                "Suggested_Solution": (
                    "Monitor rainfall, inspect soil moisture "
                    "and review irrigation requirements."
                )
            })

        # Vegetation greenness
        if ndvi < 0.30:

            alerts.append({
                **common,
                "Alert_Type": "Low Vegetation Greenness",
                "Severity": "High",
                "Reason": "NDVI indicates low vegetation greenness.",
                "Suggested_Solution": (
                    "Inspect crops, soil moisture, irrigation "
                    "and possible crop-health issues."
                )
            })

        elif ndvi < 0.40:

            alerts.append({
                **common,
                "Alert_Type": "Low Vegetation Greenness",
                "Severity": "Moderate",
                "Reason": "NDVI indicates relatively low vegetation greenness.",
                "Suggested_Solution": (
                    "Check crop growth stage, soil moisture "
                    "and local field conditions."
                )
            })

        # Conflicting indicators
        if rainfall >= 0 and ndvi < 0.35:

            alerts.append({
                **common,
                "Alert_Type": "Conflicting Indicators",
                "Severity": "Investigation",
                "Reason": (
                    "Rainfall is not below the baseline, "
                    "but vegetation greenness is low."
                ),
                "Suggested_Solution": (
                    "Investigate crop type, sowing date, "
                    "soil condition, irrigation and satellite observations."
                )
            })

    # No warning condition
    if not any(
        alert["Location"] == location
        for alert in alerts
    ):
        alerts.append({
            **common,
            "Alert_Type": "No Immediate Indicator Alert",
            "Severity": "Information",
            "Reason": "No configured warning condition was triggered.",
            "Suggested_Solution": (
                "Continue routine monitoring of rainfall "
                "and vegetation indicators."
            )
        })

result = pd.DataFrame(alerts)

result.to_csv(OUTPUT_FILE, index=False)

print("\nAGRICULTURAL ALERT SYSTEM")
print("-------------------------")
print("Grid cells analysed:", len(df))
print("Alerts generated:", len(result))

print("\nAlert distribution:")
print(result["Severity"].value_counts())

print("\nGenerated alerts:")
print(result[
    ["Location", "Alert_Type", "Severity"]
].to_string(index=False))

print("\nSaved:", OUTPUT_FILE)
