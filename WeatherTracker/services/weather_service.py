#dependency injection 

from typing import List #import the List type from the typing module to specify return types for methods
from interfaces.weather_api_client import InterfaceWeatherAPIClient #import the weather API client interface
from interfaces.weather_repositories import InterfaceWeatherRepository #import the weather repository interface
from models import WeatherRecord #import the WeatherRecord model
import utils #import utility functions for data transformation

class WeatherService:
    """_summary_

    Service layer for managing weather data.
    This class acts as an intermediary between the API client and the repository.
    Uses dependency injection to allow for flexible and testable code.
    """
    def __init__(self, api_client: InterfaceWeatherAPIClient, repository: InterfaceWeatherRepository):
        """_summary_
        Initializes the WeatherService with an API client and a repository.
        
        Args:
            api_client (InterfaceWeatherAPIClient): An instance of a weather API client.
            repository (InterfaceWeatherRepository): An instance of a weather repository.
        """
        self.api_client = api_client
        self.repository = repository
    
    def fetch_and_store_weather(self, cities: List[str]) -> None:
        """_summary_
        Fetches weather data for a given city and stores it in the repository.
        
        Args:
            cities (List[str]): A list of city names to fetch weather for.
        """
        for city in cities:
            print(f"Fetching weather data for {city}...")
            weather_data = self.api_client.fetch_weather(city)
            if weather_data:
                transformed = utils.transform_weather_data(weather_data)
                weather_entry = WeatherRecord(**transformed) #unpack the transformed data into the WeatherRecord model
                self.repository.save(weather_entry)
                print(f"Weather data for {city} saved successfully.")
            else:
                print(f"Failed to fetch weather data for {city}.")
    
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