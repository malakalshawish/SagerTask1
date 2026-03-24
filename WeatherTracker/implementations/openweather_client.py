import requests
from typing import Dict, List, Optional
from interfaces.weather_api_client import InterfaceWeatherAPIClient


class OpenWeatherClient(InterfaceWeatherAPIClient):
    """Concrete implementation of the weather API client using OpenWeatherMap."""

    def __init__(self, api_key: str, base_url: str, units: str = "metric"):
        self.api_key = api_key
        self.base_url = base_url
        self.units = units

    def fetch_weather(self, city: str) -> Optional[Dict]:
        params = {
            "q": city,
            "appid": self.api_key,
            "units": self.units,
        }
        try:
            response = requests.get(self.base_url, params=params)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Error fetching weather data for {city}: {e}")
            return None

    def fetch_weather_bulk(self, cities: List[str]) -> List[Dict]:
        results = []
        for city in cities:
            data = self.fetch_weather(city)
            if data:
                results.append(data)
        return results
