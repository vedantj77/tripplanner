from typing import TypedDict, List

class TravelPlanState(TypedDict):
    preferences: dict  # e.g., {"destination": "Paris", "budget": 1000, "interests": ["art", "food"], "dates": "2025-10-01 to 2025-10-07", "trip_duration": 3}
    destination_info: str
    itinerary: str
    weather: str