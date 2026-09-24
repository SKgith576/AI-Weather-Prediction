import TextField from "@mui/material/TextField";
import Button from "@mui/material/Button";
import { useState } from "react";

export default function SearchBox({ updateInfo }) {
  const [city, setCity] = useState("");
  const [error, setError] = useState("");

  // ===============================
  // Fetch Weather from Flask Backend
  // ===============================
  const getWeatherInfo = async () => {
    const response = await fetch("http://127.0.0.1:5000/predict", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        city: city,
      }),
    });

    const jsonResponse = await response.json();

    console.log("Backend Response:", jsonResponse);

    if (!jsonResponse.success) {
      throw new Error(jsonResponse.error);
    }

    return jsonResponse;
  };

  // ===============================
  // Handle Input Change
  // ===============================
  const handleChange = (event) => {
    setCity(event.target.value);
  };

  // ===============================
  // Handle Search
  // ===============================
  const handleSubmit = async (event) => {
    event.preventDefault();

    try {
      setError("");

      const weatherData = await getWeatherInfo();

      updateInfo(weatherData);

      setCity("");
    } catch (err) {
      console.error(err);
      setError(err.message || "Something went wrong");
    }
  };

  return (
    <div>
      <h3>🔍 Search City</h3>

      <form onSubmit={handleSubmit}>
        <TextField
          id="city"
          label="Enter City Name"
          variant="outlined"
          required
          value={city}
          onChange={handleChange}
        />

        <br />
        <br />

        <Button variant="contained" type="submit">
          Search
        </Button>

        {error && (
          <p style={{ color: "red", marginTop: "10px" }}>
            {error}
          </p>
        )}
      </form>
    </div>
  );
}