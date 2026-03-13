#Abstract Base Class
#any class that inhertits from this class must implement the methods here

from abc import ABC, abstractmethod
from typing import Dict, Optional 

class InterfaceWeatherAPIClient(ABC):
    """_summary_
    Interface for weather API clients.
    Any weather API must implement this
    Args:
        ABC (_type_): _description_
    """
    @abstractmethod #forces any child class to implement methods here
    def fetch_weather(self, city:str) -> Optional[Dict]: #Optional means that the function can return a dictionary or None
        """_summary_
        Fetch weather data for a given city.
        Args:
            city (str): The name of the city to fetch weather for.
        Returns:
            Optional[Dict]: The weather data for the city, or None if not found.
        """
        pass
    
#interface segregation principle: we can have multiple interfaces for different types of weather APIs, 
#and each API can implement the interface that is relevant to it. This allows us to have a more flexible and modular design, 
#as we can easily swap out different APIs without affecting the rest of the codebase.

#dont force classes to implement methods they dont use
#only common methods should be in the interface, and specific methods should be in separate interfaces that can be implemented by the relevant classes.
