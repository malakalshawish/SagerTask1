#stores API keys and settings 

import os
from dataclasses import dataclass
from dotenv import load_dotenv
load_dotenv()  # This loads the .env file


#a class that holds configuration settings 
@dataclass
class Config:
    api_key: str
    base_url: str

#read env vars
def load_config() -> Config:
    api_key = os.environ.get("OPENWEATHER_API_KEY")
    base_url = os.environ.get("BASE_URL", "http://api.openweathermap.org/data/2.5/weather")
    return Config(api_key=api_key, base_url=base_url)

#city list
# def load_cities() -> list[str]:
#     cities_str = os.environ.get("CITIES", "Amman, Dubai")
#     cities = [city.strip() for city in cities_str.split(",")]
#     return cities
CITIES = ["Amman", "Dubai"] #hardcoded cities list, can be replaced with env var if needed

#database path
def load_db_path() -> str:
    return os.environ.get("DB_PATH", "weather_data.db")

#units 
def load_units() -> str:
    return os.environ.get("UNITS", "metric")