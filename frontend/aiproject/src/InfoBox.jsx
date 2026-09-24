import Card from "@mui/material/Card";
import CardContent from "@mui/material/CardContent";
import CardMedia from "@mui/material/CardMedia";
import Typography from "@mui/material/Typography";

import AcUnitIcon from "@mui/icons-material/AcUnit";
import SunnyIcon from "@mui/icons-material/Sunny";
import ThunderstormIcon from "@mui/icons-material/Thunderstorm";

export default function InfoBox({ info }) {

  const COLD_URL =
    "https://www.findingtheuniverse.com/wp-content/uploads/2017/01/Blue2Bhour2BFinland_by_Laurence2BNorah.jpg";

  const HOT_URL =
    "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQmBRwIlHhrJWBnWHYKDarOXCrsXwZlYSJEwg&s";

  const RAIN_URL =
    "https://t4.ftcdn.net/jpg/01/63/96/63/360_F_163966311_qh3qSk57mw9oLPOklZigzX9zlB5DgdaM.jpg";

  const image =
    info.humidity > 80
      ? RAIN_URL
      : info.current_temperature > 15
      ? HOT_URL
      : COLD_URL;

  return (
    <div className="InfoBox">

      <h2>{info.weather}</h2>

      <Card sx={{ maxWidth: 420, margin: "20px auto" }}>

        <CardMedia
          sx={{ height: 200 }}
          image={image}
        />

        <CardContent>

          <Typography gutterBottom variant="h5">

            {info.city}, {info.country}

            {" "}

            {info.humidity > 80 ? (
              <ThunderstormIcon />
            ) : info.current_temperature > 15 ? (
              <SunnyIcon />
            ) : (
              <AcUnitIcon />
            )}

          </Typography>

          <Typography component="div">

            <p>
              🌡 <strong>Current Temperature:</strong>{" "}
              {info.current_temperature} °C
            </p>

            <p>
              🤖 <strong>AI Predicted Temperature:</strong>{" "}
              {info.predicted_temperature} °C
            </p>

            <p>
              🥵 <strong>Feels Like:</strong>{" "}
              {info.feels_like} °C
            </p>

            <p>
              💧 <strong>Humidity:</strong>{" "}
              {info.humidity} %
            </p>

            <p>
              🌬 <strong>Wind Speed:</strong>{" "}
              {info.wind_speed} m/s
            </p>

            <p>
              👀 <strong>Visibility:</strong>{" "}
              {info.visibility} km
            </p>

            <p>
              ☁ <strong>Cloud Cover:</strong>{" "}
              {info.cloud_cover} %
            </p>

            <p>
              🧭 <strong>Pressure:</strong>{" "}
              {info.pressure} mb
            </p>

            <p>
              🌦 <strong>Weather:</strong>{" "}
              {info.weather}
            </p>

            <p>
              🕒 <strong>Last Updated:</strong>{" "}
              {info.last_updated}
            </p>

          </Typography>

        </CardContent>

      </Card>

    </div>
  );
}