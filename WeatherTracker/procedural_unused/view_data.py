from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import WeatherRecord

# Connect to database
engine = create_engine('sqlite:///weather_data.db')
Session = sessionmaker(bind=engine)
session = Session()

# Query all records
records = session.query(WeatherRecord).all()

print("\n=== Weather Data ===")
for record in records:
    print(f"\n{record.city}:")
    print(f"  Temperature: {record.temperature}°C")
    print(f"  Feels like: {record.feels_like}°C")
    print(f"  Humidity: {record.humidity}%")
    print(f"  Wind Speed: {record.wind_speed} m/s")
    print(f"  Description: {record.description}")
    print(f"  Recorded: {record.timestamp}")

session.close()
