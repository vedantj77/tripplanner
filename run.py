# run.py
from workflow import app
from helper_func import clean_itinerary, clean_weather
from datetime import date, timedelta

# Set up test preferences with dropdown-like duration
today = date.today()
start_date = today + timedelta(days=30)
trip_duration = 5  # From dropdown: 3, 5, or 7
end_date = start_date + timedelta(days=trip_duration - 1)

preferences = {
    "destination": "Paris",
    "budget": 50000,
    "interests": ["art", "food"],
    "dates": f"{start_date} to {end_date}",
    "trip_duration": trip_duration
}

result = app.invoke({"preferences": preferences})
result["itinerary"] = clean_itinerary(result["itinerary"])
result["weather"] = clean_weather(result["weather"])
print("Itinerary:\n", result["itinerary"])
print("\nWeather:\n", result["weather"])