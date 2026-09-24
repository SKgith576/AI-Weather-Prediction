import os
import joblib
import numpy as np
from tensorflow.keras.models import load_model

from preprocess import prepare_model_inputs

# ==========================================================
# Paths
# ==========================================================

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_DIR = os.path.join(BASE_DIR, "model")

# ==========================================================
# Load Model
# ==========================================================

model = load_model(
    os.path.join(MODEL_DIR, "weather_model.keras")
)

# ==========================================================
# Load Output Scaler
# ==========================================================

y_scaler = joblib.load(
    os.path.join(MODEL_DIR, "y_scaler.pkl")
)

print("✅ Weather Prediction Model Loaded Successfully!")

# ==========================================================
# Predict Temperature
# ==========================================================

def predict_temperature(forecast_json):
    """
    Predict temperature from OpenWeather forecast JSON.

    Parameters
    ----------
    forecast_json : dict
        Forecast data returned by weather_service.py

    Returns
    -------
    float
        Predicted temperature in Celsius.
    """

    # ----------------------------------------
    # Prepare model inputs
    # ----------------------------------------

    X_num, X_summary, X_precip = prepare_model_inputs(
        forecast_json
    )

    # ----------------------------------------
    # Model Prediction
    # ----------------------------------------

    prediction_scaled = model.predict(

        [
            X_num,
            X_summary,
            X_precip
        ],

        verbose=0

    )

    # ----------------------------------------
    # Convert back to Celsius
    # ----------------------------------------

    prediction = y_scaler.inverse_transform(
        prediction_scaled
    )

    temperature = float(
        prediction[0][0]
    )

    return round(
        temperature,
        2
    )


# ==========================================================
# Testing
# ==========================================================

if __name__ == "__main__":

    from weather_service import get_forecast

    city = "Ranchi"

    forecast = get_forecast(city)

    temperature = predict_temperature(
        forecast
    )

    print()

    print("=" * 50)
    print("Prediction Test")
    print("=" * 50)

    print(f"City : {city}")
    print(f"Predicted Temperature : {temperature} °C")