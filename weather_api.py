import os
import requests
import pandas as pd

OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY")

def get_weekly_weather(city: str):
    """
    Fetch 7-day weather forecast using OpenWeatherMap API.
    Returns a pandas DataFrame.
    """
    if not OPENWEATHER_API_KEY:
        raise ValueError("OPENWEATHER_API_KEY not found in environment")

    try:
        # ---------------------------
        # STEP 1: Get lat/lon
        # ---------------------------
        geo_url = "https://api.openweathermap.org/geo/1.0/direct"
        geo_resp = requests.get(
            geo_url,
            params={
                "q": city,
                "limit": 1,
                "appid": OPENWEATHER_API_KEY
            },
            timeout=5
        )
        geo_data = geo_resp.json()

        if not geo_data:
            return None

        lat = geo_data[0]["lat"]
        lon = geo_data[0]["lon"]

        # ---------------------------
        # STEP 2: 7-day forecast
        # ---------------------------
        weather_url = "https://api.openweathermap.org/data/3.0/onecall"
        weather_resp = requests.get(
            weather_url,
            params={
                "lat": lat,
                "lon": lon,
                "exclude": "minutely,hourly,alerts",
                "units": "metric",
                "appid": OPENWEATHER_API_KEY
            },
            timeout=5
        )

        weather_json = weather_resp.json()
        daily = weather_json.get("daily")

        if not daily:
            return None

        # ---------------------------
        # STEP 3: Build table
        # ---------------------------
        data = []
        for day in daily[:7]:
            data.append({
                "Date": pd.to_datetime(day["dt"], unit="s").date(),
                "Min Temp (°C)": day["temp"]["min"],
                "Max Temp (°C)": day["temp"]["max"],
                "Weather": day["weather"][0]["description"].title()
            })

        df = pd.DataFrame(data)
        return df

    except Exception as e:
        print("Weather API error:", e)
        return None
