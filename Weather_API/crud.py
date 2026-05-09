from sqlalchemy.orm import Session
import models

def create_weather_record(db: Session, weather_data: dict):
    """
    Store fetched weather data into the database.
    """
    db_record = models.Weather(
        city=weather_data["city"],
        temperature=weather_data["temperature"],
        humidity=weather_data["humidity"],
        description=weather_data["description"]
    )
    db.add(db_record)
    db.commit()
    db.refresh(db_record)
    return db_record

def get_weather_records(db: Session, city: str):
    """
    Retrieve all weather records for a city.
    """
    return db.query(models.Weather).filter(models.Weather.city == city).all()
