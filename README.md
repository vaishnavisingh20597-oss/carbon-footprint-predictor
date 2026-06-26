\# Carbon Footprint Predictor for Smart Manufacturing



A machine learning system that predicts real-time CO₂ emissions from steel manufacturing operations, built to support data-driven decision-making in industrial decarbonization.



\*\*Live Demo:\*\* https://vaishnavisingh20597-oss-carbon-footprint-predi-dashboard-llnp28.streamlit.app/



\---



\## Overview



Manufacturing accounts for nearly a third of global CO₂ emissions, yet most factories only measure their carbon output after the fact. This project addresses that gap by training a predictive model on a full year of real steel factory sensor data — 35,040 readings at 15-minute intervals — to forecast CO₂ emissions before a production run begins.



The result is a three-tab interactive dashboard that gives factory operators real-time carbon intelligence: a live predictor, a scenario comparison tool, and an underlying data analysis view.



\---



\## Model Performance



Two models were trained and evaluated:



| Model | R² Score | RMSE |

|-------|----------|------|

| Random Forest | 0.9949 | 0.0012 |

| XGBoost | 0.9931 | 0.0014 |



Random Forest was selected as the final model. An R² of 0.9949 means the model accounts for 99.49% of the variation in CO₂ output — trained on the UCI Steel Industry Energy Consumption dataset with zero missing values.



\---



\## Dashboard Features



\*\*Live Predictor\*\*

Adjust factory parameters — energy usage, load type, power factor, time of day — and receive an instant CO₂ prediction with a low, moderate, or high emissions status indicator.



\*\*What-If Scenario Analysis\*\*

A line chart comparing predicted CO₂ output across Light, Medium, and Maximum load types at varying energy levels. Designed to help operators simulate operational decisions before committing to them.



\*\*Data Insights\*\*

Distribution plots and scatter analysis showing the relationship between energy consumption and emissions across the full dataset. Builds transparency around what the model learned.



\---



\## Dataset



\- Source: UCI Machine Learning Repository — Steel Industry Energy Consumption

\- Records: 35,040 (one full year, 15-minute intervals)

\- Features: energy usage, reactive power, power factor, load type, time of day, day of week

\- Target variable: CO₂ emissions in tonnes (tCO₂)

\- Missing values: none



\---



\## Tech Stack



\- Data processing: Python, Pandas, NumPy

\- Machine learning: Scikit-learn, XGBoost

\- Dashboard: Streamlit, Plotly

\- Deployment: Streamlit Community Cloud



\---



\## Policy Context



Japan has committed to carbon neutrality by 2050. METI's GX (Green Transformation) policy directs significant investment toward decarbonizing industrial operations. Separately, the EU's Carbon Border Adjustment Mechanism (CBAM) creates direct financial pressure on carbon-intensive exporters — including Japanese steel manufacturers.



A tool that makes carbon output visible and predictable at the operational level is a step toward addressing both.



\---



\## Running Locally



```bash

git clone https://github.com/vaishnavisingh20597-oss/carbon-footprint-predictor.git

cd carbon-footprint-predictor

pip install -r requirements.txt

streamlit run dashboard.py

```



\---



\## Project Structure
carbon-footprint-predictor/

├── dashboard.py

├── app.py

├── model.pkl

├── Steel_industry_data.csv

└── requirements.txt
