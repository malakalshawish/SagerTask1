from abc import ABC, abstractmethod
from typing import List

class InterfaceWeatherAPIClient(ABC):
    """_summary_

    Interface for weather API client.
    """
    
    @abstractmethod
    def fetch_weather(self, city:str) -> dict:
        pass
    
    @abstractmethod
    def fetch_weather_bulk(self, cities:List[str]) -> List[dict]:
        pass