from implementations.openweather_client import OpenWeatherClient
from repositories.django_weather_repository import DjangoWeatherRepository
from services.weather_services import WeatherService
from config import load_config, load_units

#composition root - central place to manage dependencies

_weather_service = None
def get_weather_service() -> WeatherService:
    """Factory function to create/return weather service (singleton)."""
    global _weather_service

    if _weather_service is None:
        # Load configuration
        cfg = load_config()
        units = load_units()

        # Create dependencies
        api_client = OpenWeatherClient(
            api_key=cfg.api_key,
            base_url=cfg.base_url,
            units=units
        )
        repository = DjangoWeatherRepository()

        # Create service
        _weather_service = WeatherService(
            api_client=api_client,
            repository=repository
        )

    return _weather_service



