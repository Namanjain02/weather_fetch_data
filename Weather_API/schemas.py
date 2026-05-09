from pydantic import BaseModel
from datetime import datetime

class WeatherBase(BaseModel):
    city: str
    temperature: float
    humidity: float
    description: str

class WeatherResponse(WeatherBase):
    timestamp: datetime

    class Config:
        orm_mode = True
