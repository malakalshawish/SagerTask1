from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from models import Base, WeatherRecord
from typing import List
from interfaces.weather_repositories import InterfaceWeatherRepository

class SQLAlchemyWeatherRepository(InterfaceWeatherRepository):
    """_summary_
    SQLAlchemy implementation of the weather repository.
    """
    
    def __init__(self, db_url:str):
        """_summary_
            Initializes the repository with a database URL.
            Creates the database tables if they don't exist.
        Args:
            db_url (str): _description_
        """
        self.engine = create_engine(db_url)
        Base.metadata.create_all(self.engine)
        self.Session = sessionmaker(bind=self.engine)
        
    def save(self, weather_record: WeatherRecord) -> None:
        """_summary_
        Save a weather record to the database.
        
        Args:
            weather_record (WeatherRecord): The weather record to save.
        """
        
        #create session
        session: Session = self.Session()
        #add record
        session.add(weather_record)
        #commit
        session.commit()
        #close
        session.close()
        
    def get_all(self) -> List[WeatherRecord]:
        """_summary_
        Get all weather records from the database.
        
        Returns:
            List[WeatherRecord]: A list of all weather records in the database.
        """
        session: Session = self.Session()
        #query all 
        records = session.query(WeatherRecord).all()
        session.close()
        return records
    
    def get_by_city(self, city: str) -> List[WeatherRecord]:
        """_summary_
        Get weather records for a specific city.
        
        Args:
            city (str): The name of the city to filter by.
        Returns:
            List[WeatherRecord]: A list of weather records for the specified city.
        """
        session: Session = self.Session()
        #filter by city
        records = session.query(WeatherRecord).filter(WeatherRecord.city == city).all()
        session.close()
        return records
    
    def get_recent(self, limit: int = 10) -> List[WeatherRecord]:
        """_summary_
        Get the most recent weather records.
        
        Args:
            limit (int, optional): The maximum number of records to return. Defaults to 10.
        Returns:
            List[WeatherRecord]: A list of the most recent weather records.
        """
        session: Session = self.Session()
        #order by timestamp desc and limit
        records = session.query(WeatherRecord).order_by(WeatherRecord.timestamp.desc()).limit(limit).all()
        session.close()
        return records
    
    