import streamlit as st
import joblib
import pandas as pd

# Load model
model = joblib.load("carbon_model.pkl")

st.set_page_config(
    page_title="Campus Carbon Compass 🌱",
    page_icon="🌍",
    layout="centered"
)

st.title("🌱 Campus Carbon Compass")
st.caption("An ML-powered tool to estimate daily carbon footprint of college students")

st.markdown("---")

st.subheader("📥 Enter your daily habits")

travel_mode = st.selectbox(
    "🚦 Primary mode of travel",
    ["Walking/Cycling", "Public Transport", "Two-wheeler", "Car"]
)

travel_distance = st.slider("📏 Daily travel distance (km)", 0, 50, 5)

travel_factor = {
    "Walking/Cycling": 0.0,
    "Public Transport": 0.05,
    "Two-wheeler": 0.10,
    "Car": 0.21
}

travel = travel_distance  # ML input remains numeric
electricity_level = st.selectbox(
    "⚡ Daily electricity usage",
    [
        "Low – lights + fan only",
        "Medium – fan + lights + laptop / TV",
        "High – AC / heater / heavy appliances"
    ]
)

electricity_map = {
    "Low – lights + fan only": 2.5,
    "Medium – fan + lights + laptop / TV": 5.0,
    "High – AC / heater / heavy appliances": 8.0
}

electricity = electricity_map[electricity_level]

food = st.selectbox(
    "🍽 Food preference",
    options=[0, 1, 2],
    format_func=lambda x: ["Vegetarian", "Mixed", "Non-Vegetarian"][x]
)

st.markdown("---")

if st.button("🌍 Calculate Carbon Footprint"):
    input_df = pd.DataFrame(
        [[travel, electricity, food]],
        columns=["travel_km", "electricity_kwh", "food_type"]
    )

    carbon = model.predict(input_df)[0]

    st.subheader("📊 Your Result")

    st.metric(
        label="Estimated Carbon Footprint",
        value=f"{carbon:.2f} kg CO₂ / day"
    )

    # -------- Explainability --------
    travel_part = travel_distance * travel_factor[travel_mode]
    electricity_part = electricity * 0.82
    food_part = 1.5 if food == 0 else 3.5

    total = travel_part + electricity_part + food_part

    travel_pct = (travel_part / total) * 100
    electricity_pct = (electricity_part / total) * 100
    food_pct = (food_part / total) * 100

    st.markdown("### 🔍 Feature Contribution Analysis")
    st.write(f"🚗 Travel contributes **{travel_pct:.1f}%**")
    st.write(f"⚡ Electricity contributes **{electricity_pct:.1f}%**")
    st.write(f"🍽 Food contributes **{food_pct:.1f}%**")

    # -------- Visualization --------
    st.markdown("### 📊 Contribution Breakdown")

    st.progress(travel_pct / 100)
    st.caption("🚗 Travel")

    st.progress(electricity_pct / 100)
    st.caption("⚡ Electricity")

    st.progress(food_pct / 100)
    st.caption("🍽 Food")

    # -------- Interpretation --------
    if carbon < 5:
        st.success("🟢 Low footprint — great job! Keep it up 🌱")
    elif carbon < 10:
        st.warning("🟡 Moderate footprint — small changes can help 🌍")
    else:
        st.error("🔴 High footprint — consider lifestyle changes ⚠️")

    st.markdown("### ♻️ Suggestions to reduce carbon footprint")
    st.markdown(
        """
        - 🚲 Prefer walking, cycling, or public transport  
        - 💡 Switch off unused electrical appliances  
        - 🥗 Reduce non-vegetarian meals occasionally  
        """
    )
