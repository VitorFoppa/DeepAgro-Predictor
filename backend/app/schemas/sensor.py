from pydantic import BaseModel


class SensorDataCreate(BaseModel):
    soil_moisture: float
    temperature: float
    soil_ph: float


class SensorDataResponse(BaseModel):
    id: int
    soil_moisture: float
    temperature: float
    soil_ph: float

    class Config:
        from_attributes = True