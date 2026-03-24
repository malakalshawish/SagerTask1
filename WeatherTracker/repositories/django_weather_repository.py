from typing import List
from interfaces.weather_repository import InterfaceWeatherRepository
from weather.models import WeatherRecord

class DjangoWeatherRepository(InterfaceWeatherRepository):
    """_summary_

    Django ORM implementation of weather repo.
    Args:
        InterfaceWeatherRepository (_type_): _description_
    """
    
    def save(self, weather_record) -> None:
        weather_record.save()
        
    def get_all(self) -> List[WeatherRecord]:
        return list(WeatherRecord.objects.all()) #an object is a django model instance
    
    def get_by_city(self, city:str) -> List[WeatherRecord]:
        return list(WeatherRecord.objects.filter(city=city).order_by('-timestamp')) #filter by city and order by timestamp descending
    
    def get_recent(self, limit:int) -> List[WeatherRecord]:
        return list(WeatherRecord.objects.order_by('-timestamp')[:limit])
    
    
    