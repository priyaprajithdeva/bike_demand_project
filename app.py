import streamlit as st
import pickle
import numpy as np

# ==========================================
# Load Trained Model
# ==========================================

with open("model.pkl", "rb") as file:
    model = pickle.load(file)

# ==========================================
# Page Configuration
# ==========================================

st.set_page_config(
    page_title="Bike Sharing Demand Prediction",
    page_icon="🚲",
    layout="centered"
)

st.title("🚲 Bike Sharing Demand Prediction")

st.write("Predict the total number of bike rentals based on weather and seasonal conditions.")

st.markdown("---")

# ==========================================
# User Inputs
# ==========================================

season = st.selectbox(
    "Season",
    ["Spring", "Summer", "Fall", "Winter"]
)

yr = st.selectbox(
    "Year",
    ["2011", "2012"]
)

mnth = st.selectbox(
    "Month",
    list(range(1, 13))
)

hr = st.slider(
    "Hour of the Day",
    min_value=0,
    max_value=23,
    value=12
)

holiday = st.selectbox(
    "Holiday",
    ["No", "Yes"]
)

weekday = st.selectbox(
    "Weekday",
    ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]
)

workingday = st.selectbox(
    "Working Day",
    ["No", "Yes"]
)

weathersit = st.selectbox(
    "Weather Situation",
    [
        "Clear / Few Clouds",
        "Mist / Cloudy",
        "Light Snow / Light Rain",
        "Heavy Rain / Snow"
    ]
)

temp = st.slider(
    "Normalized Temperature",
    0.0,
    1.0,
    0.50
)

atemp = st.slider(
    "Normalized Feeling Temperature",
    0.0,
    1.0,
    0.50
)

hum = st.slider(
    "Humidity",
    0.0,
    1.0,
    0.50
)

windspeed = st.slider(
    "Wind Speed",
    0.0,
    1.0,
    0.20
)

# ==========================================
# Encode Inputs
# ==========================================

season = {
    "Spring": 1,
    "Summer": 2,
    "Fall": 3,
    "Winter": 4
}[season]

yr = 0 if yr == "2011" else 1

holiday = 1 if holiday == "Yes" else 0

weekday = {
    "Sunday": 0,
    "Monday": 1,
    "Tuesday": 2,
    "Wednesday": 3,
    "Thursday": 4,
    "Friday": 5,
    "Saturday": 6
}[weekday]

workingday = 1 if workingday == "Yes" else 0

weathersit = {
    "Clear / Few Clouds": 1,
    "Mist / Cloudy": 2,
    "Light Snow / Light Rain": 3,
    "Heavy Rain / Snow": 4
}[weathersit]

features = np.array([[
    season,
    yr,
    mnth,
    hr,
    holiday,
    weekday,
    workingday,
    weathersit,
    temp,
    atemp,
    hum,
    windspeed
]])

# ==========================================
# Prediction
# ==========================================

if st.button("Predict Bike Rentals"):

    prediction = model.predict(features)

    st.markdown("---")

    st.success(
        f"🚴 Estimated Bike Rentals: **{int(prediction[0])} bikes**"
    )