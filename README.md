#  DroughtLens Maharashtra

### AI-Based Drought Risk Assessment, Agricultural Stress Detection and Geospatial Monitoring System

[![Live Dashboard](https://img.shields.io/badge/Live-Dashboard-brightgreen)](https://droughtlens-maharashtra-u5voylwblur2qj5bwv8n2z.streamlit.app/)
[![Python](https://img.shields.io/badge/Python-3.11-blue)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Framework-Streamlit-red)](https://streamlit.io/)

##  Live Application

**Explore DroughtLens Maharashtra:**

https://droughtlens-maharashtra-u5voylwblur2qj5bwv8n2z.streamlit.app/

**GitHub Repository:**

https://github.com/dhanashree-p07/DroughtLens-Maharashtra

---

## 📌 Project Overview

DroughtLens Maharashtra is an AI and geospatial analytics-based system designed to analyse historical rainfall patterns and satellite-derived vegetation information to assess drought-related agricultural stress.

The system integrates machine learning, rainfall analysis, Sentinel-2 NDVI data and interactive geospatial visualisations to identify potential agricultural stress hotspots.

It provides an interactive dashboard to explore rainfall trends, assess experimental drought-risk categories, visualise vegetation conditions and generate agricultural stress alerts.

## 🎯 Project Objectives

- Analyse historical rainfall patterns across Maharashtra.
- Estimate drought-related risk using machine learning.
- Monitor vegetation greenness using satellite-derived NDVI.
- Combine rainfall and vegetation indicators for agricultural stress assessment.
- Identify and rank potential agricultural stress hotspots.
- Generate rule-based agricultural alerts and suggested actions.
- Provide interactive maps, charts and what-if simulations.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Pandas & NumPy | Data processing |
| Scikit-learn | Machine learning |
| Random Forest | Experimental risk classification |
| SHAP | Model explainability |
| Google Earth Engine | Satellite data processing |
| Sentinel-2 | Vegetation monitoring |
| IMD Rainfall Data | Historical rainfall analysis |
| Folium | Interactive geospatial maps |
| Streamlit | Interactive dashboard |
| Matplotlib | Data visualisation |

## ✨ Key Features

### 1. Drought Risk Analysis
- Historical rainfall analysis.
- Experimental drought-risk classification.
- Rainfall deviation analysis.
- Model evaluation visualisations.

### 2. Rainfall Trend Analysis
- Historical rainfall trends.
- Monthly and seasonal rainfall analysis.
- Interactive data exploration.

### 3. Geospatial Risk Mapping
- Interactive rainfall grid-cell maps.
- Location-based nearest-grid-cell assessment.
- Spatial visualisation of risk categories.

### 4. Satellite and Vegetation Analysis
- Sentinel-2 satellite imagery.
- NDVI-based vegetation greenness analysis.
- Vegetation classification.
- Beed district agricultural monitoring for 2025.

### 5. Combined Agricultural Stress Assessment
- Integration of rainfall and NDVI indicators.
- Agricultural stress scoring.
- Relative hotspot ranking.
- Geospatial stress visualisation.

### 6. Smart Agricultural Alerts
- Rule-based agricultural alerts.
- Severity classification.
- Suggested agricultural actions.
- Downloadable alert reports.

### 7. What-if Scenario Simulator
- Interactive rainfall deviation slider.
- Interactive NDVI slider.
- Dynamic stress-score calculation.
- Instant experimental risk-level updates.

## 📊 Dataset Information

The project uses:

- IMD gridded historical rainfall datasets (2015–2025, with some years unavailable).
- Sentinel-2 satellite imagery for Beed district (2025).
- NDVI-derived vegetation information.
- Processed rainfall and agricultural stress datasets.


## ⚙️ Installation and Execution

### Step 1: Clone the repository

```bash
git clone https://github.com/dhanashree-p07/DroughtLens-Maharashtra.git
```

### Step 2: Navigate to the project

```bash
cd DroughtLens-Maharashtra
```

### Step 3: Create a virtual environment

```bash
python -m venv venv
```

### Step 4: Activate the environment

Windows:

```bash
venv\Scripts\activate
```

### Step 5: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Run the dashboard

```bash
streamlit run dashboard/app.py
```

Open the local URL displayed in your terminal.

## 🔬 Methodology

1. Collect historical rainfall data.
2. Process and analyse rainfall observations.
3. Calculate rainfall deviations and experimental risk categories.
4. Prepare datasets for machine learning.
5. Train and evaluate the Random Forest classification model.
6. Process Sentinel-2 imagery and calculate NDVI.
7. Integrate rainfall and vegetation indicators.
8. Generate agricultural stress rankings and rule-based alerts.
9. Visualise results through an interactive Streamlit dashboard.

## ⚠️ Limitations

- Risk categories and agricultural stress thresholds are experimental.
- The current model's labels are derived from rainfall-deviation thresholds; its evaluation does not establish independent future drought-prediction accuracy.
- NDVI indicates vegetation greenness and is not a definitive measure of crop health or drought.
- Satellite vegetation analysis currently focuses on Beed district for 2025.
- Location assessments represent rainfall grid cells, not verified village-level boundaries.
- Agricultural alerts are experimental and are not official government warnings.

## 🚀 Future Scope

- Incorporate historical satellite vegetation datasets.
- Expand monitoring to additional Maharashtra districts.
- Integrate verified village and administrative boundaries.
- Develop leakage-free future drought forecasting models.
- Improve agricultural recommendations using crop-specific information.
- Integrate additional environmental indicators.
- Validate the system against official drought assessments.

## 👩‍💻 Developer

**Dhanashree Pansare**

Computer Engineering | AI & Machine Learning Project

GitHub: https://github.com/dhanashree-p07

---

*DroughtLens Maharashtra — Combining AI, rainfall analytics and satellite observations for agricultural stress monitoring.*
