
from pathlib import Path

import streamlit as st
import pandas as pd
import folium

from streamlit_folium import st_folium


# ---------------------------------
# PAGE CONFIGURATION
# ---------------------------------

st.set_page_config(
    page_title="DroughtLens | Maharashtra",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded"
)

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "dataset" / "drought_ml_dataset.csv"


# ---------------------------------
# CUSTOM DESIGN
# ---------------------------------

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background-color: #0b1220;
    color: #e5edf5;
}

[data-testid="stSidebar"] {
    background-color: #101c2e;
    border-right: 1px solid #24364b;
}

[data-testid="stMetric"] {
    background: linear-gradient(135deg, #14283a, #102b2b);
    padding: 20px;
    border: 1px solid #285044;
    border-radius: 14px;
}

[data-testid="stMetricValue"] {
    color: #52e0a0;
    font-weight: 800;
}

[data-testid="stMetricLabel"] {
    color: #a9bdca;
}

h1, h2, h3 {
    color: #f1f7f5 !important;
}

p, label {
    color: #b7c7d4;
}

.hero {
    background: linear-gradient(115deg, #132c3c, #104738);
    padding: 28px;
    border-radius: 18px;
    border: 1px solid #286b53;
    margin-bottom: 22px;
}

.hero-title {
    font-size: 32px;
    font-weight: 800;
    color: #ffffff;
}

.hero-subtitle {
    color: #b9d9ce;
    font-size: 14px;
    margin-top: 8px;
}

.section-card {
    background: #142235;
    padding: 20px;
    border-radius: 14px;
    border: 1px solid #293d52;
    margin-bottom: 15px;
}

.risk-low {
    color: #52e0a0;
    font-weight: 700;
}

.risk-moderate {
    color: #f6c85f;
    font-weight: 700;
}

.risk-high {
    color: #ff9868;
    font-weight: 700;
}

.risk-severe {
    color: #ff646e;
    font-weight: 700;
}

.footer {
    text-align: center;
    color: #8194a6;
    padding: 20px;
    font-size: 12px;
}

</style>
""", unsafe_allow_html=True)


# ---------------------------------
# LOAD DATA
# ---------------------------------

@st.cache_data
def load_data():
    data = pd.read_csv(DATA_PATH)

    data["year"] = data["year"].astype(int)

    return data


try:
    df = load_data()

except Exception as error:
    st.error(f"Could not load dataset: {error}")
    st.stop()


# ---------------------------------
# SIDEBAR
# ---------------------------------

st.sidebar.markdown("## 🌿 DroughtLens")

st.sidebar.caption("MAHARASHTRA CLIMATE INTELLIGENCE")

st.sidebar.divider()

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Overview",
        "Risk Analysis",
        "Rainfall Trends",
        "Risk Map",
        "Data Explorer",
        "Location Risk Assessment",
        "Satellite & Vegetation Analysis",
        "Combined Agricultural Assessment",
        "Beed Agricultural Stress Map",
        "Agricultural Stress Intelligence",
        "Smart Agricultural Alerts",
        "What-if Scenario Simulator"
    ]
)

st.sidebar.divider()


st.sidebar.markdown("### ⚙️ Filters")

years = sorted(df["year"].unique())

selected_year = st.sidebar.selectbox(
    "Select Year",
    years,
    index=len(years) - 1
)

year_df = df[df["year"] == selected_year].copy()

risk_order = ["Low", "Moderate", "High", "Severe"]

risk_colors = {
    "Low": "#36c98f",
    "Moderate": "#f3c75f",
    "High": "#ff985e",
    "Severe": "#f05260"
}

st.sidebar.divider()

st.sidebar.caption("Project: DroughtLens Maharashtra")
st.sidebar.caption("Version 1.0 | Experimental Prototype")


# ---------------------------------
# HEADER
# ---------------------------------

st.markdown("""
<div class="hero">
    <div class="hero-title">🌾 DroughtLens Maharashtra</div>
    <div class="hero-subtitle">
        AI-Based Drought Prediction, Agricultural Stress Detection
        and Village-Level Risk Assessment System
    </div>
</div>
""", unsafe_allow_html=True)


# ---------------------------------
# OVERVIEW
# ---------------------------------

if page == "Overview":

    st.subheader("Climate Intelligence Overview")

    st.caption(
        f"Historical rainfall analysis for {selected_year}"
    )

    total_points = len(year_df)

    average_rainfall = year_df[
        "Monsoon_Rainfall_mm"
    ].mean()

    average_deviation = year_df[
        "Rainfall_Deviation_Percent"
    ].mean()

    high_severe = year_df[
        year_df["Drought_Risk"].isin(["High", "Severe"])
    ]

    high_risk_percentage = (
        len(high_severe) / total_points * 100
        if total_points else 0
    )

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Grid Observations",
        f"{total_points:,}"
    )

    c2.metric(
        "Average Monsoon Rainfall",
        f"{average_rainfall:.1f} mm"
    )

    c3.metric(
        "Average Rainfall Deviation",
        f"{average_deviation:.1f}%"
    )

    c4.metric(
        "High / Severe Grid Cells",
        f"{high_risk_percentage:.1f}%"
    )

    st.divider()

    left, right = st.columns([1.2, 1])

    with left:

        st.markdown("### Drought Risk Distribution")

        counts = (
            year_df["Drought_Risk"]
            .value_counts()
            .reindex(risk_order, fill_value=0)
        )

        st.bar_chart(counts)

    with right:

        st.markdown("### Risk Summary")

        for risk in risk_order:

            count = (
                year_df["Drought_Risk"] == risk
            ).sum()

            percentage = (
                count / total_points * 100
                if total_points else 0
            )

            st.markdown(
                f"""
                <div class="section-card">
                    <b style="color:{risk_colors[risk]}">
                        {risk}
                    </b>
                    <h3>{count:,} grid cells</h3>
                    <span>{percentage:.1f}% of observations</span>
                </div>
                """,
                unsafe_allow_html=True
            )

    st.markdown("### Historical Rainfall Overview")

    annual = (
        df.groupby("year")["Monsoon_Rainfall_mm"]
        .mean()
    )

    st.line_chart(annual)

    st.caption(
        "Annual values show average monsoon rainfall across "
        "the available grid cells."
    )



    


# ---------------------------------
# RISK ANALYSIS
# ---------------------------------



elif page == "Risk Analysis":

    st.subheader("Drought Risk Analysis")

    st.write(
        f"Risk classification for the selected year: {selected_year}"
    )

    counts = (
        year_df["Drought_Risk"]
        .value_counts()
        .reindex(risk_order, fill_value=0)
    )

    st.bar_chart(counts)

    st.markdown("### Risk Category Details")

    summary = pd.DataFrame({
        "Risk Category": risk_order,
        "Grid Cells": [int(counts[x]) for x in risk_order],
        "Percentage": [
            round(counts[x] / len(year_df) * 100, 2)
            if len(year_df) else 0
            for x in risk_order
        ]
    })

    st.dataframe(
        summary,
        width="stretch",
        hide_index=True
    )

    st.info(
        "Risk categories are experimental rainfall-anomaly "
        "classifications, not official drought declarations."
    )
    
    # Explainable AI - SHAP Analysis
    st.markdown("---")
    st.subheader("Explainable AI | SHAP Analysis")

    st.write(
        "Understand how rainfall and geographical features "
        "influence the Random Forest drought-risk classification."
    )

    shap_path = BASE_DIR / "dashboard" / "shap_summary.png"

    if shap_path.exists():
        st.image(str(shap_path), width="stretch")
    else:
        st.error("SHAP summary image not found.")
    
    # Model Performance
    st.markdown("---")
    st.subheader("Model Performance & Evaluation")

    col1, col2 = st.columns(2)

    confusion_path = BASE_DIR / "dashboard" / "confusion_matrix.png"
    importance_path = BASE_DIR / "dashboard" / "feature_importance.png"

    with col1:
        st.markdown("### Confusion Matrix")

        if confusion_path.exists():
            st.image(str(confusion_path), width="stretch")
        else:
            st.error("Confusion matrix image not found.")

    with col2:
        st.markdown("### Feature Importance")

        if importance_path.exists():
            st.image(str(importance_path), width="stretch")
        else:
            st.error("Feature importance image not found.")

    st.warning(
        "The 100% accuracy reflects reproduction of experimental "
        "rainfall-based labels. It is not independent validation "
        "of real-world drought prediction."
    )



# ---------------------------------
# RAINFALL TRENDS
# ---------------------------------

elif page == "Rainfall Trends":

    st.subheader("Historical Rainfall Trends")

    annual = (
        df.groupby("year")
        .agg(
            Average_Rainfall=("Monsoon_Rainfall_mm", "mean"),
            Average_Deviation=("Rainfall_Deviation_Percent", "mean")
        )
        .reset_index()
    )

    st.markdown("### Average Monsoon Rainfall")

    st.line_chart(
        annual.set_index("year")["Average_Rainfall"]
    )

    st.markdown("### Rainfall Deviation")

    st.bar_chart(
        annual.set_index("year")["Average_Deviation"]
    )

    st.markdown("### Annual Data")

    st.dataframe(
        annual,
        use_container_width=True,
        hide_index=True
    )


# ---------------------------------
# RISK MAP
# ---------------------------------

elif page == "Risk Map":

    st.subheader("Maharashtra Drought Risk Map")

    st.caption(
        "Grid-cell rainfall risk visualization — "
        "not exact district or village boundaries."
    )

    map_df = year_df.dropna(
        subset=["LATITUDE", "LONGITUDE", "Drought_Risk"]
    )

    m = folium.Map(
        location=[19.5, 76.5],
        zoom_start=6,
        tiles="CartoDB dark_matter"
    )

    for _, row in map_df.iterrows():

        risk = row["Drought_Risk"]

        folium.CircleMarker(
            location=[
                row["LATITUDE"],
                row["LONGITUDE"]
            ],
            radius=5,
            color=risk_colors.get(risk, "#ffffff"),
            fill=True,
            fill_color=risk_colors.get(risk, "#ffffff"),
            fill_opacity=0.8,
            weight=1,
            tooltip=f"{risk} Risk",
            popup=f"""
                Year: {selected_year}<br>
                Risk: {risk}<br>
                Monsoon Rainfall:
                {row['Monsoon_Rainfall_mm']:.2f} mm<br>
                Deviation:
                {row['Rainfall_Deviation_Percent']:.2f}%
            """
                ).add_to(m)

    st_folium(
        m,
        width=None,
        height=600,
        use_container_width=True
    )

# ---------------------------------
# DATA EXPLORER
# ---------------------------------

elif page == "Data Explorer":

    st.subheader("Rainfall Data Explorer")

    st.caption(
        "Explore grid-level rainfall and drought-risk observations."
    )

    risk_filter = st.multiselect(
        "Select Risk Categories",
        ["Low", "Moderate", "High", "Severe"],
        default=["Low", "Moderate", "High", "Severe"]
    )

    explorer_df = year_df[
        year_df["Drought_Risk"].isin(risk_filter)
    ].copy()

    st.metric(
        "Filtered Observations",
        f"{len(explorer_df):,}"
    )

    st.dataframe(
        explorer_df,
        width="stretch",
        hide_index=True
    )

    csv = explorer_df.to_csv(index=False)

    st.download_button(
        "Download Filtered Data",
        data=csv,
        file_name=f"droughtlens_{selected_year}_data.csv",
        mime="text/csv"
    )

# ---------------------------------
# LOCATION RISK ASSESSMENT
# ---------------------------------

elif page == "Location Risk Assessment":

    st.subheader("Location-Based Drought Risk Assessment")

    st.write(
        "Enter geographical coordinates to find the nearest "
        "rainfall grid cell and its experimental drought-risk category."
    )

    col1, col2 = st.columns(2)

    with col1:
        latitude = st.number_input(
            "Enter Latitude",
            min_value=15.5,
            max_value=22.0,
            value=19.0,
            step=0.01
        )

    with col2:
        longitude = st.number_input(
            "Enter Longitude",
            min_value=72.5,
            max_value=81.0,
            value=75.75,
            step=0.01
        )

    location_df = year_df.dropna(
        subset=[
            "LATITUDE",
            "LONGITUDE",
            "Drought_Risk"
        ]
    ).copy()

    if location_df.empty:

        st.warning("No rainfall grid data available.")

    else:

        location_df["Distance"] = (
            (location_df["LATITUDE"] - latitude) ** 2
            + (location_df["LONGITUDE"] - longitude) ** 2
        )

        nearest = location_df.loc[
            location_df["Distance"].idxmin()
        ]

        st.markdown("### Nearest Grid Cell Assessment")

        c1, c2, c3 = st.columns(3)

        c1.metric(
            "Drought Risk",
            nearest["Drought_Risk"]
        )

        c2.metric(
            "Monsoon Rainfall",
            f"{nearest['Monsoon_Rainfall_mm']:.2f} mm"
        )

        c3.metric(
            "Rainfall Deviation",
            f"{nearest['Rainfall_Deviation_Percent']:.2f}%"
        )

        st.write(
            f"**Nearest grid coordinates:** "
            f"{nearest['LATITUDE']}, {nearest['LONGITUDE']}"
        )

        st.write(f"**Selected year:** {selected_year}")

        st.info(
            "This result represents the nearest available rainfall "
            "grid cell, not an exact village-level measurement."
        )

# ---------------------------------
# SATELLITE & VEGETATION ANALYSIS
# ---------------------------------

elif page == "Satellite & Vegetation Analysis":

    st.subheader("Satellite-Based Vegetation Analysis")

    st.caption(
        "Sentinel-2 satellite NDVI analysis for Beed district, 2025."
    )

    st.markdown("### NDVI Overview")

    c1, c2, c3 = st.columns(3)

    c1.metric("Average NDVI", "0.4603")
    c2.metric("Minimum NDVI", "-1.0000")
    c3.metric("Maximum NDVI", "1.0000")

    st.markdown("### Beed District NDVI Map")

    ndvi_map_path = (
        BASE_DIR / "dashboard" / "beed_ndvi_map.png"
    )

    if ndvi_map_path.exists():

        st.image(
            str(ndvi_map_path),
            caption="Beed District Vegetation Greenness - 2025",
            width="stretch"
        )

    else:

        st.warning("NDVI map image was not found.")

    st.markdown("### Vegetation Classification")

    vegetation_path = (
        BASE_DIR / "dataset" /
        "beed_vegetation_classification.csv"
    )

    if vegetation_path.exists():

        vegetation_df = pd.read_csv(vegetation_path)

        st.dataframe(
            vegetation_df,
            width="stretch",
            hide_index=True
        )

        st.download_button(
            "Download Vegetation Classification",
            data=vegetation_df.to_csv(index=False),
            file_name="beed_vegetation_classification.csv",
            mime="text/csv"
        )

    else:

        st.warning("Vegetation classification CSV was not found.")

    st.info(
        "NDVI measures vegetation greenness. It does not independently "
        "confirm drought or crop health."
    )

# ---------------------------------
# COMBINED AGRICULTURAL ASSESSMENT
# ---------------------------------

elif page == "Combined Agricultural Assessment":

    st.subheader("Combined Agricultural Stress Assessment")

    st.caption(
        "Integrated rainfall and satellite vegetation assessment "
        "for Beed district, 2025."
    )

    combined_path = (
        BASE_DIR / "dataset" /
        "beed_combined_stress_assessment_2025.csv"
    )

    if combined_path.exists():

        combined_df = pd.read_csv(combined_path)

        c1, c2, c3 = st.columns(3)

        c1.metric(
            "Average Rainfall",
            f"{combined_df['Rainfall_2025_mm'].mean():.2f} mm"
        )

        c2.metric(
            "Average Rainfall Deviation",
            f"{combined_df['Rainfall_Deviation_Percent'].mean():.2f}%"
        )

        c3.metric(
            "Average NDVI",
            f"{combined_df['Average_NDVI'].mean():.3f}"
        )

        st.divider()

        st.markdown("### Rainfall vs Vegetation Analysis")

        st.scatter_chart(
            combined_df,
            x="Rainfall_Deviation_Percent",
            y="Average_NDVI",
            x_label="Rainfall Deviation (%)",
            y_label="Average NDVI"
        )

        st.markdown("### Combined Assessment Data")

        st.dataframe(
            combined_df,
            width="stretch",
            hide_index=True
        )

        st.download_button(
            "Download Combined Assessment CSV",
            data=combined_df.to_csv(index=False),
            file_name="beed_combined_stress_assessment_2025.csv",
            mime="text/csv"
        )

        st.info(
            "This is an experimental combined assessment. "
            "Rainfall deviation and NDVI are indicators, not "
            "official drought or crop-health classifications."
        )

    else:

        st.error("Combined agricultural assessment CSV not found.")







# ---------------------------------
# BEED AGRICULTURAL STRESS MAP
# ---------------------------------

elif page == "Beed Agricultural Stress Map":

    st.subheader("Beed Agricultural Stress Map")

    st.caption(
        "Combined rainfall and vegetation assessment "
        "for Beed district, 2025."
    )

    combined_path = (
        BASE_DIR / "dataset" /
        "beed_combined_stress_assessment_2025.csv"
    )

    if not combined_path.exists():

        st.error("Beed combined assessment CSV not found.")

    else:

        beed_df = pd.read_csv(combined_path)

        indicator = st.selectbox(
            "Select Map Indicator",
            ["Rainfall Deviation", "Vegetation Greenness (NDVI)"]
        )

        m = folium.Map(
            location=[19.0, 75.75],
            zoom_start=9,
            tiles="CartoDB positron"
        )

        for _, row in beed_df.iterrows():

            if indicator == "Rainfall Deviation":

                value = row["Rainfall_Deviation_Percent"]

                color = (
                    "red" if value < 0
                    else "orange" if value < 20
                    else "green"
                )

                label = f"Rainfall Deviation: {value:.2f}%"

            else:

                value = row["Average_NDVI"]

                color = (
                    "red" if value < 0.2
                    else "orange" if value < 0.4
                    else "green"
                )

                label = f"Average NDVI: {value:.3f}"

            folium.CircleMarker(
                location=[
                    row["LATITUDE"],
                    row["LONGITUDE"]
                ],
                radius=7,
                color=color,
                fill=True,
                fill_color=color,
                fill_opacity=0.8,
                tooltip=label,
                popup=label
            ).add_to(m)

        st_folium(
            m,
            width=None,
            height=550,
            use_container_width=True
        )

        st.markdown("### Map Legend")

        if indicator == "Rainfall Deviation":

            st.markdown(
                "🔴 Red: Below historical average  \n"
                "🟠 Orange: 0% to below 20% above average  \n"
                "🟢 Green: 20% or more above average"
            )

        else:

            st.markdown(
                "🔴 Red: NDVI below 0.2  \n"
                "🟠 Orange: NDVI from 0.2 to below 0.4  \n"
                "🟢 Green: NDVI 0.4 or above"
            )

        st.caption(
            "Marker colours are visualization bands, not official "
            "drought or crop-health classifications. Grid locations "
            "are approximate."
        )

elif page == "Agricultural Stress Intelligence":

    st.title("🌾 Agricultural Stress Intelligence")
    st.markdown(
        "Identify and rank agricultural stress hotspots using rainfall "
        "and satellite vegetation indicators."
    )

    hotspot_file = (
        BASE_DIR / "dataset" /
        "beed_agricultural_hotspots_2025.csv"
    )

    if hotspot_file.exists():

        hotspot_df = pd.read_csv(hotspot_file)

        # Summary metrics
        col1, col2, col3 = st.columns(3)

        col1.metric("Total Grid Cells", len(hotspot_df))

        col2.metric(
            "Average Stress Score",
            f"{hotspot_df['Agricultural_Stress_Score'].mean():.2f}"
        )

        col3.metric(
            "Highest Stress Score",
            f"{hotspot_df['Agricultural_Stress_Score'].max():.2f}"
        )

        st.divider()

        # Stress distribution
        st.subheader("Agricultural Stress Distribution")

        counts = (
            hotspot_df["Agricultural_Stress_Level"]
            .value_counts()
            .reindex(
                ["Low", "Moderate", "High", "Severe"],
                fill_value=0
            )
        )

        st.bar_chart(counts)

        st.divider()

        # Top hotspots
        st.subheader("Top 10 Agricultural Stress Hotspots")

        st.dataframe(
            hotspot_df[
                [
                    "Hotspot_Rank",
                    "LATITUDE",
                    "LONGITUDE",
                    "Rainfall_Deviation_Percent",
                    "Average_NDVI",
                    "Agricultural_Stress_Score",
                    "Agricultural_Stress_Level"
                ]
            ].head(10),
            width="stretch",
            hide_index=True
        )

        # Download results
        st.download_button(
            "Download Hotspot Analysis CSV",
            data=hotspot_df.to_csv(index=False),
            file_name="beed_agricultural_hotspots_2025.csv",
            mime="text/csv"
        )

        st.caption(
            "Experimental assessment using 2025 rainfall and NDVI data. "
            "Grid cells are approximate locations, not village boundaries. "
            "Scores are relative indicators, not official crop-loss or "
            "drought classifications."
        )

    else:
        st.error("Hotspot dataset not found. Run the analysis script first.")
    
elif page == "Smart Agricultural Alerts":

    st.title("🚨 Smart Agricultural Alert System")
    st.write(
        "Location-based agricultural warnings and suggested solutions "
        "using rainfall and satellite vegetation indicators."
    )

    alert_file = (
        BASE_DIR / "dataset" /
        "beed_agricultural_alerts_2025.csv"
    )

    if alert_file.exists():

        alerts_df = pd.read_csv(alert_file)

        # Alert filters
        st.subheader("Filter Alerts")

        col1, col2 = st.columns(2)

        with col1:
            severity_options = sorted(
                alerts_df["Severity"].unique().tolist()
            )

            selected_severity = st.multiselect(
                "Select alert severity",
                severity_options,
                default=severity_options
            )

        with col2:
            alert_options = sorted(
                alerts_df["Alert_Type"].unique().tolist()
            )

            selected_types = st.multiselect(
                "Select alert type",
                alert_options,
                default=alert_options
            )

        filtered = alerts_df[
            alerts_df["Severity"].isin(selected_severity)
            & alerts_df["Alert_Type"].isin(selected_types)
        ].copy()

        st.divider()

        # Metrics
        c1, c2, c3 = st.columns(3)

        c1.metric("Total Alerts", len(filtered))

        c2.metric(
            "Locations with Alerts",
            filtered["Location"].nunique()
        )

        c3.metric(
            "High Severity Alerts",
            int((filtered["Severity"] == "High").sum())
        )

        st.divider()

        st.subheader("Agricultural Alerts and Solutions")

        if not filtered.empty:

            for _, alert in filtered.iterrows():

                with st.expander(
                    f"{alert['Alert_Type']} | "
                    f"{alert['Location']} | "
                    f"{alert['Severity']}"
                ):

                    st.write("**Location:**", alert["Location"])

                    st.write("**Severity:**", alert["Severity"])

                    st.write("**Why was this alert generated?**")

                    st.info(alert["Reason"])

                    st.write("**Suggested solution**")

                    st.success(alert["Suggested_Solution"])

                    st.write(
                        "**Rainfall deviation:**",
                        f"{alert['Rainfall_Deviation_Percent']:.2f}%"
                    )

                    st.write(
                        "**Average NDVI:**",
                        f"{alert['Average_NDVI']:.3f}"
                    )

            st.download_button(
                "Download Alert Report",
                data=filtered.to_csv(index=False),
                file_name="DroughtLens_Agricultural_Alerts.csv",
                mime="text/csv"
            )

        else:
            st.warning("No alerts match the selected filters.")

        st.caption(
            "Alerts are generated using experimental screening rules. "
            "They are not official drought warnings or verified crop diagnoses."
        )

    else:
        st.error("Alert dataset not found. Run the alert engine first.")
    
elif page == "What-if Scenario Simulator":

    st.title("🌦️ What-if Agricultural Scenario Simulator")

    st.write(
        "Change rainfall and vegetation conditions to understand "
        "how the experimental agricultural stress score responds."
    )

    st.info(
        "This simulator uses hypothetical values. It does not predict "
        "actual future drought conditions."
    )

    st.subheader("Adjust Environmental Conditions")

    col1, col2 = st.columns(2)

    with col1:
        rainfall = st.slider(
            "Rainfall Deviation (%)",
            min_value=-60,
            max_value=100,
            value=0,
            step=1
        )

    with col2:
        ndvi = st.slider(
            "Vegetation NDVI",
            min_value=0.0,
            max_value=1.0,
            value=0.46,
            step=0.01
        )






    # Calculate experimental stress scores
    rainfall_stress = max(
        0,
        min(100, (-rainfall / 30) * 100)
    )

    vegetation_stress = max(
        0,
        min(100, ((0.5 - ndvi) / 0.5) * 100)
    )

    agricultural_stress = (
        0.5 * rainfall_stress +
        0.5 * vegetation_stress
    )

    # Classify experimental score
    if agricultural_stress >= 70:
        stress_level = "Severe"
    elif agricultural_stress >= 50:
        stress_level = "High"
    elif agricultural_stress >= 30:
        stress_level = "Moderate"
    else:
        stress_level = "Low"

    st.divider()

    st.subheader("Scenario Results")

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Rainfall Stress",
        f"{rainfall_stress:.1f}/100"
    )

    c2.metric(
        "Vegetation Stress",
        f"{vegetation_stress:.1f}/100"
    )

    c3.metric(
        "Agricultural Stress",
        f"{agricultural_stress:.1f}/100"
    )

    st.subheader("Experimental Stress Classification")

    st.progress(
        int(agricultural_stress) / 100
    )

    st.markdown(f"### {stress_level} Stress")

    st.write("### Indicator Explanation")

    if rainfall < -10:
        st.warning(
            "Rainfall is below the selected historical baseline. "
            "Check local rainfall and soil moisture."
        )
    else:
        st.success(
            "No configured rainfall deficit warning is triggered."
        )

    if ndvi < 0.4:
        st.warning(
            "Vegetation greenness is relatively low. "
            "Inspect crop condition and soil moisture."
        )
    else:
        st.success(
            "NDVI is not below the configured low-greenness threshold."
        )

    st.write("### Suggested Actions")

    if rainfall_stress >= 50 and vegetation_stress >= 30:

        st.error(
            "Multiple warning indicators are present. "
            "Prioritise field inspection, check water availability "
            "and consult an agricultural expert."
        )

    elif rainfall_stress >= 30:

        st.warning(
            "Review soil moisture, rainfall conditions "
            "and irrigation availability."
        )

    elif vegetation_stress >= 30:

        st.warning(
            "Inspect crop growth, soil conditions, "
            "irrigation and possible crop-health issues."
        )

    else:

        st.success(
            "Continue routine rainfall and vegetation monitoring."
        )

    st.caption(
        "The score uses the same experimental 50:50 rainfall-NDVI "
        "formula as your hotspot analysis. It is not a validated "
        "agricultural or drought prediction model."
    )



       


