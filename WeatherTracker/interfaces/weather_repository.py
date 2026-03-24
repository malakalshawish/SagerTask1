from abc import ABC, abstractmethod 
from typing import List

class InterfaceWeatherRepository(ABC):
    """_summary_

    Interface for weather repository.
    """
    
    @abstractmethod
    def save(self, weather_record) -> None:
        pass
    
    @abstractmethod
    def get_all(self) -> List:
        pass
    
    @abstractmethod
    def get_by_city(self, city:str) -> List:
        pass
    
    @abstractmethod
    def get_recent(self, limit:int) -> List:
        pass