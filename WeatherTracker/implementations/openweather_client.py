import requests
from typing import Dict, Optional
from interfaces.weather_api_client import InterfaceWeatherAPIClient

class OpenWeatherClient(InterfaceWeatherAPIClient):
    """
    Client for fetching weather data from the OpenWeather API.
    """
    def __init__(self, api_key:str, base_url: str, units: str = "metric"):
        """_summary_
        Initializes client with configuration.
        
        Args:
            api_key (str): Your OpenWeather API key.
            base_url (str): The base URL for the OpenWeather API.
            units (str, optional): Units for temperature. Defaults to "metric".
        """
        self.api_key = api_key
        self.base_url = base_url
        self.units = units

    def fetch_weather(self, city: str) -> Optional[Dict]:
        """_summary_
        Fetches weather data for a given city.
        
        Args:
            city (str): The name of the city to fetch weather for.
        Returns:
            Optional[Dict]: The weather data for the city, or None if not found.
        """
        params = {
            "q": city,
            "appid": self.api_key,
            "units": self.units
        }
        try:
            response = requests.get(self.base_url, params=params)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Error fetching weather data for {city}: {e}")
            return None
