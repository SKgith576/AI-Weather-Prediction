import SearchBox from "./SearchBox";
import InfoBox from "./InfoBox";
import { useState } from "react";

export default function WeatherApp() {

  const [weatherInfo, setWeatherInfo] = useState({

    success: false,

    city: "Search a City",
    country: "",

    current_temperature: 0,
    predicted_temperature: 0,

    feels_like: 0,

    humidity: 0,
    pressure: 0,
    visibility: 0,
    wind_speed: 0,
    cloud_cover: 0,

    weather: "",
    weather_icon: "",

    last_updated: ""

  });

  const updateInfo = (newInfo) => {
    console.log("Updated Weather Data:", newInfo);
    setWeatherInfo(newInfo);
  };

  return (
    <div>
      <h2>🌤 AI Weather Temperature Predictor</h2>

      <SearchBox updateInfo={updateInfo} />

      <InfoBox info={weatherInfo} />
    </div>
  );
}