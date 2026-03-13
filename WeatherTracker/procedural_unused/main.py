import api_client, config, models, utils 
import sqlalchemy

def setup_database(db_url: str):
    engine = sqlalchemy.create_engine(db_url)
    models.Base.metadata.create_all(engine)
    return engine

def fetch_and_store_weather_data(cities: list, api_key: str, base_url: str, db_url: str, units: str):
    engine = setup_database(db_url)
    Session = sqlalchemy.orm.sessionmaker(bind=engine)
    session = Session()

    for city in cities:
        print(f"Fetching weather for {city}...")
        weather_data = api_client.fetch_weather_data(city, api_key, base_url, units)
        if weather_data:
            transformed = utils.transform_weather_data(weather_data)
            weather_entry = models.WeatherRecord(**transformed)
            session.add(weather_entry)
            print(f"✓ Saved weather data for {city}")
    
    session.commit()
    session.close()
    
def main():
    cfg = config.load_config()
    cities = config.CITIES# Or just config.CITIES if you made it a constant
    db_path = config.load_db_path()
    units = config.load_units()
    db_url = f"sqlite:///{db_path}"
    fetch_and_store_weather_data(cities, cfg.api_key, cfg.base_url, db_url, units)


if __name__ == "__main__":
    main()
