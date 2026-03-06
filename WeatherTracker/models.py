from sqlalchemy import create_engine, Column, Integer, String, Text, Boolean, DateTime, ForeignKey, Table, Float
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
from datetime import datetime
from pathlib import Path

Base = declarative_base() #Base is a base class for all our models. It provides the necessary functionality for SQLAlchemy to map our classes to database tables.

class WeatherRecord(Base):
    """
    WeatherRecord model - represents weather_records table
    """
    __tablename__ = 'weather_records' #__tablename__ is a special attribute that tells SQLAlchemy the name of the table in the database that this class maps to.
    # Define columns, primary key, and relationships. Each attribute corresponds to a column in the database table.
    id = Column(Integer, primary_key=True, autoincrement=True) #the primary key is needed to uniquely identify each record in the weather_records table. it allows us to perform operations like updates and deletes on specific records without ambiguity.
    city = Column(String(100), nullable=False)
    timestamp = Column(DateTime, default=datetime.utcnow)
    temperature = Column(Float, nullable=False)
    feels_like = Column(Float, nullable=False)
    humidity = Column(Integer, nullable=False)
    wind_speed = Column(Float, nullable=False)
    description = Column(String(255), nullable=False)

    def __repr__(self): #__repr__ is a special method that defines the string representation of the object, useful for debugging and logging.
        return f"<WeatherRecord(id={self.id}, city='{self.city}', timestamp='{self.timestamp}', temperature={self.temperature}, feels_like={self.feels_like}, humidity={self.humidity}, wind_speed={self.wind_speed}, description='{self.description}')>"