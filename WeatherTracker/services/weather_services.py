from typing import List
from interfaces.weather_api_client import InterfaceWeatherAPIClient
from interfaces.weather_repository import InterfaceWeatherRepository
from weather.models import WeatherRecord  # Import Django model
import utils

class WeatherService:
    """Service layer - business logic remains the same."""

    def __init__(self, api_client: InterfaceWeatherAPIClient, repository: InterfaceWeatherRepository):
        self.api_client = api_client
        self.repository = repository

    def fetch_and_store_weather(self, cities: List[str]) -> None:
        """Fetch and store weather data."""
        for city in cities:
            weather_data = self.api_client.fetch_weather(city)
            if weather_data:
                transformed = utils.transform_weather_data(weather_data)
                # Create Django model instance
                weather_entry = WeatherRecord(**transformed)
                self.repository.save(weather_entry)
                
                
    def get_all_weather_records(self) -> List[WeatherRecord]:
        """_summary_
        Retrieves all weather records from the repository.
        
        Returns:
            List[WeatherRecord]: A list of all weather records in the repository.
        """
        return self.repository.get_all()

    def get_weather_by_city(self, city: str) -> List[WeatherRecord]:
        """_summary_
        Retrieves weather records for a specific city from the repository.
        
        Args:
            city (str): The name of the city to filter by.
        Returns:
            List[WeatherRecord]: A list of weather records for the specified city.
        """
        return self.repository.get_by_city(city)
    
    def get_recent_weather_records(self, limit: int = 10) -> List[WeatherRecord]:
        """_summary_
        Retrieves the most recent weather records from the repository.
        
        Args:
            limit (int, optional): The maximum number of records to return. Defaults to 10.
        Returns:
            List[WeatherRecord]: A list of the most recent weather records.
        """       
        return self.repository.get_recent(limit)