"""
Weather API Router
Provides weather data for agricultural decision-making.
Currently serves mock data — ready for real API integration (OpenWeatherMap, etc.)
"""

from fastapi import APIRouter, Query

router = APIRouter(prefix="/api", tags=["weather"])

# Mock weather data for major agricultural regions
WEATHER_DATA = {
    "delhi": {
        "location": "Delhi, India",
        "temperature": 28,
        "feels_like": 31,
        "humidity": 65,
        "wind_speed": 12,
        "wind_direction": "NW",
        "visibility": 8,
        "condition": "Partly Cloudy",
        "condition_hi": "आंशिक बादल",
        "uv_index": 7,
        "rain_probability": 20,
        "forecast": [
            {"day": "Today", "temp_high": 32, "temp_low": 22, "condition": "Partly Cloudy"},
            {"day": "Tomorrow", "temp_high": 34, "temp_low": 23, "condition": "Sunny"},
            {"day": "Day 3", "temp_high": 30, "temp_low": 21, "condition": "Light Rain"},
            {"day": "Day 4", "temp_high": 28, "temp_low": 20, "condition": "Thunderstorms"},
            {"day": "Day 5", "temp_high": 31, "temp_low": 22, "condition": "Sunny"},
        ],
        "agricultural_advisory": {
            "en": "Good conditions for wheat harvesting. Avoid irrigation if rain is expected. Monitor for late blight in potato crops due to humidity.",
            "hi": "गेहूं की कटाई के लिए अच्छी स्थितियां। बारिश की संभावना हो तो सिंचाई से बचें। आर्द्रता के कारण आलू में लेट ब्लाइट की निगरानी करें।"
        }
    },
    "punjab": {
        "location": "Ludhiana, Punjab",
        "temperature": 26,
        "feels_like": 28,
        "humidity": 70,
        "wind_speed": 8,
        "wind_direction": "W",
        "visibility": 6,
        "condition": "Hazy",
        "condition_hi": "धुंधला",
        "uv_index": 6,
        "rain_probability": 30,
        "forecast": [
            {"day": "Today", "temp_high": 30, "temp_low": 18, "condition": "Hazy"},
            {"day": "Tomorrow", "temp_high": 32, "temp_low": 19, "condition": "Sunny"},
            {"day": "Day 3", "temp_high": 28, "temp_low": 17, "condition": "Cloudy"},
            {"day": "Day 4", "temp_high": 26, "temp_low": 16, "condition": "Rain"},
            {"day": "Day 5", "temp_high": 29, "temp_low": 18, "condition": "Partly Cloudy"},
        ],
        "agricultural_advisory": {
            "en": "Wheat harvest season. Ensure timely harvesting before rains. Prepare fields for upcoming Kharif sowing.",
            "hi": "गेहूं की कटाई का मौसम। बारिश से पहले समय पर कटाई सुनिश्चित करें। आगामी खरीफ बुवाई के लिए खेत तैयार करें।"
        }
    },
    "maharashtra": {
        "location": "Pune, Maharashtra",
        "temperature": 34,
        "feels_like": 36,
        "humidity": 40,
        "wind_speed": 15,
        "wind_direction": "SW",
        "visibility": 10,
        "condition": "Hot & Sunny",
        "condition_hi": "गर्म और धूप",
        "uv_index": 9,
        "rain_probability": 5,
        "forecast": [
            {"day": "Today", "temp_high": 38, "temp_low": 24, "condition": "Hot & Sunny"},
            {"day": "Tomorrow", "temp_high": 39, "temp_low": 25, "condition": "Hot"},
            {"day": "Day 3", "temp_high": 37, "temp_low": 24, "condition": "Partly Cloudy"},
            {"day": "Day 4", "temp_high": 36, "temp_low": 23, "condition": "Sunny"},
            {"day": "Day 5", "temp_high": 38, "temp_low": 25, "condition": "Hot"},
        ],
        "agricultural_advisory": {
            "en": "High temperatures — increase irrigation frequency for summer crops. Mulch to conserve soil moisture. Avoid midday pesticide spraying.",
            "hi": "उच्च तापमान — गर्मी की फसलों में सिंचाई बढ़ाएं। मिट्टी की नमी बचाने के लिए मल्चिंग करें। दोपहर में कीटनाशक छिड़काव से बचें।"
        }
    },
    "up": {
        "location": "Lucknow, Uttar Pradesh",
        "temperature": 30,
        "feels_like": 33,
        "humidity": 55,
        "wind_speed": 10,
        "wind_direction": "E",
        "visibility": 7,
        "condition": "Clear Sky",
        "condition_hi": "साफ आसमान",
        "uv_index": 8,
        "rain_probability": 10,
        "forecast": [
            {"day": "Today", "temp_high": 35, "temp_low": 22, "condition": "Clear"},
            {"day": "Tomorrow", "temp_high": 36, "temp_low": 23, "condition": "Sunny"},
            {"day": "Day 3", "temp_high": 34, "temp_low": 22, "condition": "Partly Cloudy"},
            {"day": "Day 4", "temp_high": 33, "temp_low": 21, "condition": "Cloudy"},
            {"day": "Day 5", "temp_high": 35, "temp_low": 23, "condition": "Sunny"},
        ],
        "agricultural_advisory": {
            "en": "Sugarcane planting season. Ensure adequate irrigation for newly planted setts. Monitor for early shoot borer.",
            "hi": "गन्ना बुवाई का मौसम। नए लगाए टुकड़ों के लिए पर्याप्त सिंचाई सुनिश्चित करें। शुरुआती तना छेदक की निगरानी करें।"
        }
    },
    "gujarat": {
        "location": "Ahmedabad, Gujarat",
        "temperature": 36,
        "feels_like": 39,
        "humidity": 35,
        "wind_speed": 18,
        "wind_direction": "W",
        "visibility": 10,
        "condition": "Hot & Windy",
        "condition_hi": "गर्म और हवादार",
        "uv_index": 10,
        "rain_probability": 0,
        "forecast": [
            {"day": "Today", "temp_high": 40, "temp_low": 26, "condition": "Hot"},
            {"day": "Tomorrow", "temp_high": 41, "temp_low": 27, "condition": "Very Hot"},
            {"day": "Day 3", "temp_high": 39, "temp_low": 26, "condition": "Hot & Dry"},
            {"day": "Day 4", "temp_high": 38, "temp_low": 25, "condition": "Hot"},
            {"day": "Day 5", "temp_high": 40, "temp_low": 27, "condition": "Very Hot"},
        ],
        "agricultural_advisory": {
            "en": "Extreme heat — irrigate cotton and groundnut in evening only. Watch for heat stress symptoms in crops. Avoid sulphur spraying above 35°C.",
            "hi": "अत्यधिक गर्मी — कपास और मूंगफली में केवल शाम को सिंचाई करें। फसलों में गर्मी तनाव के लक्षण देखें। 35°C से ऊपर सल्फर छिड़काव से बचें।"
        }
    },
}


@router.get("/weather")
async def get_weather(
    location: str = Query(default="delhi", description="Location/state name"),
    language: str = Query(default="en", description="Response language (en/hi)")
):
    """
    Get weather information for a location.
    
    Currently uses mock data. To integrate a real weather API:
    1. Sign up for OpenWeatherMap (free tier)
    2. Replace mock data with API call
    3. The response structure remains the same
    """
    loc_key = location.lower().strip().replace(" ", "")

    # Try to match location
    data = None
    for key, value in WEATHER_DATA.items():
        if key in loc_key or loc_key in key or loc_key in value["location"].lower():
            data = value
            break

    if not data:
        data = WEATHER_DATA["delhi"]  # Default to Delhi

    return {
        "location": data["location"],
        "temperature": data["temperature"],
        "feels_like": data["feels_like"],
        "humidity": data["humidity"],
        "wind_speed": data["wind_speed"],
        "wind_direction": data["wind_direction"],
        "visibility": data["visibility"],
        "condition": data["condition_hi"] if language == "hi" else data["condition"],
        "uv_index": data["uv_index"],
        "rain_probability": data["rain_probability"],
        "forecast": data["forecast"],
        "agricultural_advisory": data["agricultural_advisory"].get(language, data["agricultural_advisory"]["en"]),
        "data_source": "mock (integrate OpenWeatherMap API for live data)"
    }
