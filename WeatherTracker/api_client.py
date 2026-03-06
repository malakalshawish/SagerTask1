import requests
import json
from typing import Dict, List, Optional


def fetch_weather_data(city: str, api_key: str, base_url: str, units: str = "metric") -> Optional[Dict]:
    """
    Fetches weather data for a given city using the OpenWeatherMap API.

    Args:
        city (str): The name of the city to fetch weather data for.
        api_key (str): Your OpenWeatherMap API key.

    Returns:
        Optional[Dict]: A dictionary containing weather data if successful, None otherwise.
    """
    params = {
        "q": city,
        "appid": api_key,
        "units": units
    }
    try:
        response = requests.get(base_url, params=params)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error fetching weather data for {city}: {e}")
        return None