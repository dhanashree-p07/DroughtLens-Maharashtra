
import pandas as pd
import matplotlib.pyplot as plt

# Read monthly rainfall CSV
df = pd.read_csv(
    "dataset/maharashtra_monthly_rainfall_2025.csv"
)

# Create bar chart
plt.figure(figsize=(12, 6))

plt.bar(
    df["month"],
    df["average_rainfall_mm"]
)

plt.title("Monthly Rainfall Pattern - Maharashtra (2025)")
plt.xlabel("Month")
plt.ylabel("Rainfall (mm)")

plt.xticks(rotation=45)
plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()

# Save graph
plt.savefig("dataset/monthly_rainfall_chart.png")

plt.show()

print("Rainfall graph saved successfully!")
