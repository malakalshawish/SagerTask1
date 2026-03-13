#composition root 

from implementations.openweather_client import OpenWeatherClient
from implementations.sqlalchemy_repository import SQLAlchemyWeatherRepository
from config import load_config, load_db_path, load_units, CITIES
from services.weather_service import WeatherService 

def main():
    """_summary_

    Main function to set up and run the WeatherTracker application using dependency injection.
    """
    #load configuration
    cfg = load_config() #a function that loads the configuration from a file or environment variables.
    db_path = load_db_path() #a function that loads the database path from a configuration file or environment variable.
    units = load_units() #a function that loads the units for temperature from a configuration file or environment variable. 
    cities = CITIES
    db_url = f"sqlite:///{db_path}"
    
    #create instances of the API client and repository
    api_client = OpenWeatherClient(api_key=cfg.api_key, base_url=cfg.base_url, units=units)
    
    repository = SQLAlchemyWeatherRepository(db_url=db_url)
    
    #create the weather service with the API client and repository
    weather_service = WeatherService(api_client=api_client, repository=repository)
    
    #create the WeatherTracker with the weather service
    print("Fetching and Storing WEather Data")
    weather_service.fetch_and_store_weather(cities)
    
    print("All Weather Records:")
    records = weather_service.get_all_weather_records()
    for record in records:
        print(f"{record.city}: {record.temperature}°C, {record.description} at {record.timestamp}")
        
if __name__ == "__main__":
    main()