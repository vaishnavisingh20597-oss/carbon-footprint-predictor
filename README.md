\# 🌿 Carbon Footprint Predictor for Smart Manufacturing



An AI-powered CO₂ emission prediction system for steel manufacturing plants, built to support carbon neutrality goals in industrial operations.



🔗 \*\*Live Demo:\*\* https://vaishnavisingh20597-oss-carbon-footprint-predi-dashboard-llnp28.streamlit.app/



\---



\## 📌 Problem Statement



Manufacturing industries are among the largest contributors to global CO₂ emissions. Factory managers currently have no real-time way to predict carbon output before a production run begins — decisions are made reactively, after emissions have already occurred.



This project solves that by predicting CO₂ emissions in real time based on factory operating conditions, enabling proactive, data-driven decisions that support Japan's GX (Green Transformation) carbon neutrality target of 2050.



\---



\## 🎯 Key Features



\- \*\*Live CO₂ Predictor\*\* — adjust factory parameters and get instant emission predictions

\- \*\*What-If Scenario Analysis\*\* — compare emissions across Light, Medium, and Maximum load types

\- \*\*Data Insights Dashboard\*\* — visualize energy vs CO₂ correlations from real factory data

\- \*\*Status Alerts\*\* — green, yellow, and red indicators for emission levels



\---



\## 📊 Dataset



\- \*\*Source:\*\* UCI Machine Learning Repository — Steel Industry Energy Consumption

\- \*\*Size:\*\* 35,040 readings (full year, every 15 minutes)

\- \*\*Features:\*\* Energy usage, reactive power, power factor, load type, time of day

\- \*\*Target:\*\* CO₂ emissions in tonnes (tCO₂)

\- \*\*Missing values:\*\* None



\---



\## 🤖 Machine Learning Model



| Model | R² Score | RMSE |

|-------|----------|------|

| Random Forest | \*\*0.9949\*\* | 0.0012 |

| XGBoost | 0.9931 | 0.0014 |



\*\*Winner: Random Forest\*\* — saved and deployed as the prediction engine.



R² of 0.9949 means the model explains \*\*99.49% of the variation\*\* in CO₂ emissions.



\---



\## 🛠️ Tech Stack



| Layer | Technology |

|-------|-----------|

| Data Processing | Python, Pandas, NumPy |

| Machine Learning | Scikit-learn, XGBoost |

| Dashboard | Streamlit, Plotly |

| Deployment | Streamlit Community Cloud |

| Version Control | Git, GitHub |



\---



\## 🌏 Policy Relevance



This project directly aligns with:

\- \*\*Japan's GX (Green Transformation) Policy\*\* — carbon neutrality by 2050

\- \*\*METI's Green Innovation Fund\*\* — ¥2 trillion investment in industrial decarbonization

\- \*\*EU Carbon Border Adjustment Mechanism (CBAM)\*\* — helping Japanese manufacturers reduce compliance costs on carbon-heavy exports



\---



\## 🚀 How to Run Locally



```bash

git clone https://github.com/vaishnavisingh20597-oss/carbon-footprint-predictor.git

cd carbon-footprint-predictor

pip install -r requirements.txt

streamlit run dashboard.py

```



\---



\## 📁 Project Structure

