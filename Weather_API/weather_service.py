import requests

API_KEY = "f9103936e09e73a2c7b64bf47ecf974f"  # 🔒 Replace with your actual API key
BASE_URL = "https://api.openweathermap.org/data/2.5/weather?q=Delhi&appid=YOUR_API_KEY&units=metric"

def fetch_weather_data(city: str):
    """
    Fetch weather data for a given city from OpenWeather API.
    """
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    response = requests.get(BASE_URL, params=params)
    data = response.json()

    if response.status_code != 200:
        raise Exception(data.get("message", "Failed to fetch weather data"))

    weather_info = {
        "city": data["name"],
        "temperature": data["main"]["temp"],
        "humidity": data["main"]["humidity"],
        "description": data["weather"][0]["description"]
    }
    return weather_info
