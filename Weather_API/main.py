from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database import Base, engine, SessionLocal
import models
import crud
import schemas
from weather_service import fetch_weather_data

# Create DB tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI()

# Dependency to get DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def read_root():
    return {"message": "Welcome to the Weather Data Analytics API!"}

# POST endpoint to fetch and store weather
@app.post("/weather/{city}", response_model=schemas.WeatherResponse)
async def add_weather(city: str, db: Session = Depends(get_db)):
    try:
        weather_data = fetch_weather_data(city)
        record = crud.create_weather_record(db, weather_data)
        return record
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
