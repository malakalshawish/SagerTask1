import json
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import WeatherRecord
import utils

# 1. Connect to database and query records
engine = create_engine('sqlite:///weather_data.db')
Session = sessionmaker(bind=engine)
session = Session()
records = session.query(WeatherRecord).all()

# 2. Convert each record to dict using utils.record_to_dict()
records_dict = [utils.record_to_dict(record) for record in records]

# 3. Save to a JSON file called 'weather_export.json'
with open('weather_export.json', 'w') as f:
    json.dump(records_dict, f, indent=2)

session.close()
