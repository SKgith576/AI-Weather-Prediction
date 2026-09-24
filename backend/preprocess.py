import os
import joblib
import numpy as np
from datetime import datetime

# ==========================================================
# Load Encoders and Scaler
# ==========================================================

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_DIR = os.path.join(BASE_DIR, "model")

summary_encoder = joblib.load(
    os.path.join(MODEL_DIR, "summary_encoder.pkl")
)

precip_encoder = joblib.load(
    os.path.join(MODEL_DIR, "precip_encoder.pkl")
)

x_scaler = joblib.load(
    os.path.join(MODEL_DIR, "x_scaler.pkl")
)

# ==========================
# DEBUG (Temporary)
# ==========================

# print("Scaler loaded:", type(x_scaler))
# print("Number of features:", x_scaler.n_features_in_)
# print("Data min:", x_scaler.data_min_)
# print("Data max:", x_scaler.data_max_)

# ==========================================================
# Mapping OpenWeather labels to Dataset labels
# ==========================================================

SUMMARY_MAPPING = {

  # ---------- Clear ----------
    "clear sky": "Clear",

    # ---------- Clouds ----------
    "few clouds": "Partly Cloudy",
    "scattered clouds": "Partly Cloudy",
    "broken clouds": "Mostly Cloudy",
    "overcast clouds": "Overcast",

    # ---------- Rain ----------
    "light rain": "Light Rain",
    "moderate rain": "Rain",
    "heavy intensity rain": "Heavy Rain",
    "very heavy rain": "Heavy Rain",

    # ---------- Drizzle ----------
    "light intensity drizzle": "Drizzle",
    "drizzle": "Drizzle",

    # ---------- Snow ----------
    "light snow": "Snow",
    "snow": "Snow",

    # ---------- Fog ----------
    "mist": "Foggy",
    "fog": "Foggy",
    "haze": "Foggy",
    "smoke": "Foggy",
    "dust": "Foggy",
    "sand": "Foggy",
    "ash": "Foggy",

    # ---------- Wind ----------
    "squalls": "Windy",
    "tornado": "Windy"

}

# ==========================================================
# Numerical Feature Extraction
# ==========================================================

def extract_numerical_features(forecast_list):

    numerical_features = []

    for item in forecast_list[:24]:

        dt = datetime.strptime(
            item["dt_txt"],
            "%Y-%m-%d %H:%M:%S"
        )

        row = [

            # Humidity
            item["main"]["humidity"] /100,

            # Wind Speed (convert m/s → km/h)
            item["wind"]["speed"] * 3.6,

            # Pressure
            item["main"]["pressure"],

            # Visibility (meters → km)
            item["visibility"] / 1000,

            # Cloud Cover
            item["clouds"]["all"] / 100,

            # Apparent Temperature
            item["main"]["feels_like"],

            # Wind Bearing
            item["wind"]["deg"],

            # Hour
            dt.hour,

            # Day
            dt.day,

            # Month
            dt.month

        ]

        numerical_features.append(row)

    return np.array(numerical_features)

# ==========================================================
# Weather Summary Sequence
# ==========================================================

def extract_summary_sequence(forecast_list):

    summaries = []

    for item in forecast_list[:24]:

        description = item["weather"][0]["description"].lower()

        # Exact match
        if description in SUMMARY_MAPPING:
            mapped_summary = SUMMARY_MAPPING[description]

        # Handle unseen descriptions
        elif "thunder" in description:
            mapped_summary = "Rain"

        elif "rain" in description:
            mapped_summary = "Rain"

        elif "drizzle" in description:
            mapped_summary = "Drizzle"

        elif "snow" in description:
            mapped_summary = "Snow"

        elif "cloud" in description:
            mapped_summary = "Partly Cloudy"

        elif any(word in description for word in
                 ["mist", "fog", "haze", "smoke", "dust", "sand", "ash"]):
            mapped_summary = "Foggy"

        elif "clear" in description:
            mapped_summary = "Clear"

        else:
            mapped_summary = "Partly Cloudy"

        summaries.append(mapped_summary)

    return summaries

# ==========================================================
# Precipitation Sequence
# ==========================================================

def extract_precip_sequence(forecast_list):

    precip = []

    for item in forecast_list[:24]:

        description = item["weather"][0]["description"].lower()

        if "snow" in description:
            precip.append("snow")
        else:
            precip.append("rain")

    return precip
# ==========================================================
# Encode Summary & Precipitation
# ==========================================================

def encode_sequences(summary_sequence, precip_sequence):

    valid_labels = set(summary_encoder.classes_)

    summary_sequence = [
        label if label in valid_labels else "Rain"
        for label in summary_sequence
    ]

    summary_encoded = summary_encoder.transform(summary_sequence)

    precip_encoded = precip_encoder.transform(precip_sequence)

    return summary_encoded, precip_encoded

# ==========================================================
# Scale Numerical Features
# ==========================================================

def scale_numerical_features(X_num):

    return x_scaler.transform(X_num)

# ==========================================================
# Prepare Complete Model Inputs
# ==========================================================

def prepare_model_inputs(forecast_json):

    forecast = forecast_json["list"]

    # ---------------------------
    # Numerical Features
    # ---------------------------

    X_num = extract_numerical_features(
        forecast
    )

    # Scale

    X_num = scale_numerical_features(
        X_num
    )
    # print("\nScaled Numerical Features:")
    # print(X_num[0])

    # ---------------------------
    # Summary Sequence
    # ---------------------------

    summary_sequence = extract_summary_sequence(
        forecast
    )

    # ---------------------------
    # Precipitation Sequence
    # ---------------------------

    precip_sequence = extract_precip_sequence(
        forecast
    )
    
    # ===========================
    # DEBUG PRINTS
    # ===========================

    # print("\nSummary Sequence:")
    # print(summary_sequence[:10])

    # print("\nPrecipitation Sequence:")
    # print(precip_sequence[:10])

    # ---------------------------
    # Encode
    # ---------------------------
    
    
    X_summary, X_precip = encode_sequences(

        summary_sequence,

        precip_sequence

    )

    # ---------------------------
    # Add Batch Dimension
    # ---------------------------

    X_num = np.expand_dims(
        X_num,
        axis=0
    )

    X_summary = np.expand_dims(
        X_summary,
        axis=0
    )

    X_precip = np.expand_dims(
        X_precip,
        axis=0
    )

    return X_num, X_summary, X_precip


# ==========================================================
# Testing
# ==========================================================

if __name__ == "__main__":

    from weather_service import get_forecast

    data = get_forecast("Ranchi")

    X_num, X_summary, X_precip = prepare_model_inputs(data)

    print()

    print("Numerical Shape :", X_num.shape)

    print("Summary Shape   :", X_summary.shape)

    print("Precip Shape    :", X_precip.shape)

    print()

    print("Preprocessing Successful ✅")