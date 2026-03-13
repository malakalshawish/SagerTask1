#repository interface 

from abc import ABC, abstractmethod
from typing import List
from models import WeatherRecord

class InterfaceWeatherRepository(ABC):
    """_summary_
    Interface for weather repositories.
    Any database must implement this.
    
    Args:
        ABC (_type_): _description_
    """
    @abstractmethod
    def save(self, weather_record: WeatherRecord) -> None:
        """_summary_
        Save a weather record to the database.
        
        Args:
            weather_record (WeatherRecord): The weather record to save.
        """
        pass
    
    @abstractmethod
    def get_all(self) -> List[WeatherRecord]:
        """_summary_
        Get all weather records from the database.
        
        Returns:
            List[WeatherRecord]: A list of all weather records in the database.
        """
        pass
    
    @abstractmethod
    def get_by_city(self, city: str) -> List[WeatherRecord]:
        """_summary_
        Get weather records for a specific city.
        
        Args:
            city (str): The name of the city to filter by.
        Returns:
            List[WeatherRecord]: A list of weather records for the specified city.
        """
        pass
    
    @abstractmethod
    def get_recent(self, limit: int = 10) -> List[WeatherRecord]:
        """_summary_
        Get the most recent weather records.
        
        Args:
            limit (int, optional): The maximum number of records to return. Defaults to 10.
        Returns:
            List[WeatherRecord]: A list of the most recent weather records.
        """
        pass
    
    