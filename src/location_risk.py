
import pandas as pd

def predict_location_risk(latitude, longitude, year=2025):

    data = pd.read_csv(
        "dataset/drought_ml_dataset.csv"
    )

    model_data = data[data["year"] == year]

    if model_data.empty:
        return "No data available for this year"

    distances = (
        (model_data["LATITUDE"] - latitude) ** 2
        + (model_data["LONGITUDE"] - longitude) ** 2
    )

    nearest_index = distances.idxmin()
    result = model_data.loc[nearest_index]

    return {
        "Latitude": result["LATITUDE"],
        "Longitude": result["LONGITUDE"],
        "Rainfall (mm)": round(
            result["Monsoon_Rainfall_mm"], 2
        ),
        "Rainfall Deviation (%)": round(
            result["Rainfall_Deviation_Percent"], 2
        ),
        "Drought Risk": result["Drought_Risk"]
    }


if __name__ == "__main__":

    result = predict_location_risk(
        latitude=18.99,
        longitude=75.76
    )

    print("\nDROUGHTLENS LOCATION RISK REPORT")
    print("--------------------------------")

    for key, value in result.items():
        print(f"{key}: {value}")
