import requests

# -------------------------------------
# OpenWeather API Configuration
# -------------------------------------
API_KEY = "1ca1cf8ec587f0b1fb7662795be0247c"

FORECAST_URL = "https://api.openweathermap.org/data/2.5/forecast"


# -------------------------------------
# Fetch 5-Day Weather Forecast
# -------------------------------------
def get_forecast(city):

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    response = requests.get(FORECAST_URL, params=params)

    if response.status_code != 200:
        raise Exception("Invalid City Name")

    return response.json()


# -------------------------------------
# Testing
# -------------------------------------
if __name__ == "__main__":

    city = "Ranchi"

    data = get_forecast(city)

    print("City :", data["city"]["name"])

    print("Country :", data["city"]["country"])

    print()

    print("Total Forecast Records :", len(data["list"]))

    print()

    print("First Forecast Record")

    print(data["list"][0])