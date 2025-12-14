import json
import re

def clean_itinerary(text: str) -> str:
    """Clean itinerary text."""
    if not text or text == "Predefined itinerary available" or text == "Smart template will be used":
        return text
    
    # Basic cleaning for any LLM output
    text = text.replace('<|assistant|>', '').replace('<|end|>', '')
    
    # Ensure markdown headers
    text = re.sub(r'#+\s*(Day\s+\d+)', r'## \1', text, flags=re.IGNORECASE)
    
    return text.strip()

def clean_weather(raw_weather: str) -> str:
    """Clean weather data."""
    if isinstance(raw_weather, dict):
        try:
            # Handle dictionary format
            if "location" in raw_weather and "current" in raw_weather:
                loc = raw_weather["location"]["name"]
                cond = raw_weather["current"]["condition"]["text"]
                temp = raw_weather["current"]["temp_c"]
                return f"🌤️ {loc}: {cond}, {temp}°C"
        except:
            pass
    
    # Return as-is if it's already a string
    if isinstance(raw_weather, str):
        if raw_weather.startswith('🌤️'):
            return raw_weather
        return f"🌤️ {raw_weather}"
    
    return "🌤️ Weather information"