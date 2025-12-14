from langgraph.graph import StateGraph, END
from tavily import TavilyClient
from typing import TypedDict
import os
from dotenv import load_dotenv
from predefined_itineraries import ITINERARIES

load_dotenv()

# Initialize Tavily only if API key exists
try:
    tavily = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))
    TAVILY_AVAILABLE = True
except:
    TAVILY_AVAILABLE = False
    print("⚠️ Tavily API not available")

class TravelPlanState(TypedDict):
    preferences: dict
    itinerary: str
    weather: str
    is_predefined: bool

def gather_preferences(state: TravelPlanState):
    destination = state["preferences"].get("destination", "").lower().strip()
    is_predefined = destination in ITINERARIES
    
    return {
        "preferences": state["preferences"],
        "is_predefined": is_predefined
    }

def generate_itinerary(state: TravelPlanState):
    """Generate itinerary - only for predefined destinations."""
    # For non-predefined destinations, return empty - handled in app.py
    if state.get("is_predefined", False):
        return {"itinerary": "Predefined itinerary available"}
    else:
        return {"itinerary": "Smart template will be used"}

def check_weather(state: TravelPlanState):
    """Get weather info."""
    if not TAVILY_AVAILABLE:
        destination = state['preferences']['destination']
        return {"weather": f"Check weather forecast for {destination} before traveling"}
    
    destination = state['preferences']['destination']
    
    try:
        query = f"Weather forecast {destination} next week"
        weather_data = tavily.search(query=query, max_results=1)
        
        if weather_data and weather_data.get("results"):
            weather_text = weather_data["results"][0]["content"][:150]
            return {"weather": f"🌤️ {weather_text}..."}
        else:
            return {"weather": f"🌤️ Check local weather for {destination}"}
            
    except Exception:
        return {"weather": f"🌤️ Weather info for {destination}"}

# Build workflow
workflow = StateGraph(TravelPlanState)
workflow.add_node("gather_preferences", gather_preferences)
workflow.add_node("generate_itinerary", generate_itinerary)
workflow.add_node("check_weather", check_weather)

workflow.add_edge("gather_preferences", "generate_itinerary")
workflow.add_edge("generate_itinerary", "check_weather")

workflow.set_entry_point("gather_preferences")
workflow.add_edge("check_weather", END)

app = workflow.compile()