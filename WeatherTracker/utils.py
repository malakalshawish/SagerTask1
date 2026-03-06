
import datetime
from typing import Dict, List

def transform_weather_data(raw_data: Dict) -> Dict:
    """
    Transforms raw weather data from the API into a more structured format.

    Args:
        raw_data (Dict): The raw weather data returned by the API.
    Returns:
        Dict: A structured dictionary containing relevant weather information.
    """
    if not raw_data:
        return {}

    transformed_data = {
        "city": raw_data.get("name"),
        "temperature": raw_data.get("main", {}).get("temp"),
        "feels_like": raw_data.get("main", {}).get("feels_like"),
        "humidity": raw_data.get("main", {}).get("humidity"),
        "description": raw_data.get("weather", [{}])[0].get("description"),
        "wind_speed": raw_data.get("wind", {}).get("speed"),
        "timestamp": datetime.datetime.fromtimestamp(raw_data.get("dt"))
    }
    return transformed_data


def record_to_dict(record) -> Dict:
    """
    Converts a WeatherRecord object to a dictionary (JSON-serializable).
    
    Args:
        record: A WeatherRecord SQLAlchemy object
    
    Returns:
        Dict: A dictionary representation of the weather record
    """
    # Your code here
    # Hint: return a dictionary with all the fields
    # Don't forget to convert timestamp to string!
    return {
        "id": record.id,
        "city": record.city,
        "temperature": record.temperature,
        "feels_like": record.feels_like,
        "humidity": record.humidity,
        "description": record.description,
        "wind_speed": record.wind_speed,
        "timestamp": record.timestamp.isoformat()  # Convert datetime to string
    }