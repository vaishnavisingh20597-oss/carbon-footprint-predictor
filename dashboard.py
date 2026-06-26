import streamlit as st
import pandas as pd
import numpy as np
import joblib
import plotly.express as px
import plotly.graph_objects as go

# ── Load model and data ───────────────────────────────────
model = joblib.load('model.pkl')
df = pd.read_csv('Steel_industry_data.csv')
df['date'] = pd.to_datetime(df['date'], dayfirst=True)
df['hour'] = df['date'].dt.hour
df['month'] = df['date'].dt.month
df['WeekStatus'] = df['WeekStatus'].map({'Weekday': 0, 'Weekend': 1})
df['Load_Type'] = df['Load_Type'].map({'Light_Load': 0, 'Medium_Load': 1, 'Maximum_Load': 2})
df['Day_of_week'] = df['Day_of_week'].map({
    'Monday': 0, 'Tuesday': 1, 'Wednesday': 2,
    'Thursday': 3, 'Friday': 4, 'Saturday': 5, 'Sunday': 6
})

# ── Page config ───────────────────────────────────────────
st.set_page_config(
    page_title="Carbon Footprint Predictor",
    page_icon="🌿",
    layout="wide"
)

# ── Header ────────────────────────────────────────────────
st.title("🌿 Carbon Footprint Predictor")
st.markdown("**AI-powered CO₂ emission prediction for smart manufacturing**")
st.divider()

# ── Tabs ──────────────────────────────────────────────────
tab1, tab2, tab3 = st.tabs(["🔮 Live Predictor", "📊 What-If Scenario", "📈 Data Insights"])

# ══ TAB 1: Live Predictor ═════════════════════════════════
with tab1:
    st.subheader("Predict CO₂ emissions for a production run")
    st.markdown("Adjust the factory parameters and get an instant CO₂ prediction.")

    col1, col2 = st.columns(2)

    with col1:
        usage = st.slider("Energy Usage (kWh)", 0.0, 100.0, 10.0, 0.1)
        lagging_r = st.slider("Lagging Reactive Power (kVarh)", 0.0, 100.0, 5.0, 0.1)
        leading_r = st.slider("Leading Reactive Power (kVarh)", 0.0, 10.0, 1.0, 0.1)
        lagging_pf = st.slider("Lagging Power Factor", 0.0, 100.0, 80.0, 0.1)

    with col2:
        leading_pf = st.slider("Leading Power Factor", 0.0, 100.0, 90.0, 0.1)
        nsm = st.slider("NSM (seconds from midnight)", 0, 86400, 43200, 60)
        hour = st.slider("Hour of Day", 0, 23, 12)
        month = st.slider("Month", 1, 12, 6)
        week_status = st.selectbox("Week Status", ["Weekday", "Weekend"])
        day = st.selectbox("Day of Week", ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"])
        load_type = st.selectbox("Load Type", ["Light_Load", "Medium_Load", "Maximum_Load"])

    # Encode inputs
    week_encoded = 0 if week_status == "Weekday" else 1
    load_encoded = {"Light_Load": 0, "Medium_Load": 1, "Maximum_Load": 2}[load_type]
    day_encoded = {"Monday":0,"Tuesday":1,"Wednesday":2,"Thursday":3,"Friday":4,"Saturday":5,"Sunday":6}[day]

    input_data = pd.DataFrame([{
        'Usage_kWh': usage,
        'Lagging_Current_Reactive.Power_kVarh': lagging_r,
        'Leading_Current_Reactive_Power_kVarh': leading_r,
        'Lagging_Current_Power_Factor': lagging_pf,
        'Leading_Current_Power_Factor': leading_pf,
        'NSM': nsm,
        'hour': hour,
        'month': month,
        'WeekStatus': week_encoded,
        'Day_of_week': day_encoded,
        'Load_Type': load_encoded
    }])

    prediction = model.predict(input_data)[0]

    st.divider()
    col_a, col_b, col_c = st.columns(3)
    col_a.metric("Predicted CO₂ Output", f"{prediction:.4f} tCO₂")
    col_b.metric("Energy Input", f"{usage} kWh")
    col_c.metric("Carbon Intensity", f"{(prediction/usage*1000):.2f} gCO₂/kWh" if usage > 0 else "N/A")

    if prediction < 0.05:
        st.success("✅ Low emissions — efficient production conditions")
    elif prediction < 0.15:
        st.warning("⚠️ Moderate emissions — consider load optimization")
    else:
        st.error("🔴 High emissions — review energy source and load type")

# ══ TAB 2: What-If Scenario ═══════════════════════════════
with tab2:
    st.subheader("What-If Scenario Analysis")
    st.markdown("Compare CO₂ output across different load types and energy levels.")

    energy_range = np.arange(5, 101, 5)
    results = []

    for load_val, load_name in [(0, "Light Load"), (1, "Medium Load"), (2, "Maximum Load")]:
        for e in energy_range:
            row = pd.DataFrame([{
                'Usage_kWh': e,
                'Lagging_Current_Reactive.Power_kVarh': 5.0,
                'Leading_Current_Reactive_Power_kVarh': 1.0,
                'Lagging_Current_Power_Factor': 80.0,
                'Leading_Current_Power_Factor': 90.0,
                'NSM': 43200,
                'hour': 12,
                'month': 6,
                'WeekStatus': 0,
                'Day_of_week': 0,
                'Load_Type': load_val
            }])
            pred = model.predict(row)[0]
            results.append({'Energy (kWh)': e, 'Load Type': load_name, 'CO₂ (tCO₂)': round(pred, 4)})

    results_df = pd.DataFrame(results)
    fig = px.line(
        results_df, x='Energy (kWh)', y='CO₂ (tCO₂)',
        color='Load Type',
        title='Predicted CO₂ Emissions by Energy Usage and Load Type',
        markers=True
    )
    st.plotly_chart(fig, use_container_width=True)

    st.markdown("### Key Insight")
    st.info("💡 Shifting from Maximum Load to Light Load operations can significantly reduce CO₂ emissions — a direct lever for manufacturers targeting Japan's carbon neutrality 2050 goal.")

# ══ TAB 3: Data Insights ══════════════════════════════════
with tab3:
    st.subheader("Dataset Insights")

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Records", "35,040")
    col2.metric("Model Accuracy (R²)", "99.49%")
    col3.metric("Avg CO₂ per reading", f"{df['CO2(tCO2)'].mean():.4f} tCO₂")

    st.markdown("### CO₂ Emissions by Load Type")
    load_map = {0: 'Light Load', 1: 'Medium Load', 2: 'Maximum Load'}
    df['Load_Label'] = df['Load_Type'].map(load_map)
    fig2 = px.box(df, x='Load_Label', y='CO2(tCO2)', color='Load_Label',
                  title='CO₂ Distribution by Load Type')
    st.plotly_chart(fig2, use_container_width=True)

    st.markdown("### Energy vs CO₂ Correlation")
    fig3 = px.scatter(df.sample(2000), x='Usage_kWh', y='CO2(tCO2)',
                      color='Load_Label', opacity=0.5,
                      title='Energy Usage vs CO₂ Emissions (2000 sample points)')
    st.plotly_chart(fig3, use_container_width=True)