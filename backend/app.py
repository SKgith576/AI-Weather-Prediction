from flask import Flask, jsonify, request
from flask_cors import CORS

from weather_service import get_forecast
from predict import predict_temperature

app = Flask(__name__)
CORS(app)


# ==========================================================
# Home Route
# ==========================================================

@app.route("/")
def home():
    return jsonify({
        "message": "Weather Temperature Prediction API is Running"
    })


# ==========================================================
# Predict Temperature
# ==========================================================

@app.route("/predict", methods=["POST"])
def predict():

    try:

        data = request.get_json()

        if not data:
            return jsonify({
                "success": False,
                "error": "No JSON data received."
            }), 400

        city = data.get("city")

        if not city:
            return jsonify({
                "success": False,
                "error": "City name is required."
            }), 400

        # ------------------------------------
        # Fetch Weather Forecast
        # ------------------------------------

        forecast = get_forecast(city)

        # ------------------------------------
        # Predict Temperature
        # ------------------------------------

        predicted_temperature = predict_temperature(forecast)

        # ------------------------------------
        # Current Weather Details
        # ------------------------------------

        current = forecast["list"][0]

        return jsonify({

            "success": True,

            "city": forecast["city"]["name"],
            "country": forecast["city"]["country"],

            "current_temperature": current["main"]["temp"],
            "feels_like": current["main"]["feels_like"],
            "humidity": current["main"]["humidity"],
            "pressure": current["main"]["pressure"],

            "visibility": current.get("visibility", 0) / 1000,

            "wind_speed": current["wind"]["speed"],

            "cloud_cover": current["clouds"]["all"],

            "weather": current["weather"][0]["description"],

            "weather_icon": current["weather"][0]["icon"],

            "last_updated": current["dt_txt"],

            "predicted_temperature": predicted_temperature,

            "unit": "°C"

        })

    except Exception as e:

        return jsonify({

            "success": False,

            "error": str(e)

        }), 500


# ==========================================================
# Run Server
# ==========================================================

if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )