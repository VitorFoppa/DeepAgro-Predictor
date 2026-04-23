from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List

from app.core.deps import get_db
from app.models.sensor import SensorData
from app.schemas.sensor import SensorDataCreate, SensorDataResponse
from app.services.simulator import generate_sensor_data
from app.services.sensor_service import save_sensor_data
from app.ml.predict import predict_irrigation

router = APIRouter()


@router.post(
    "/sensor-data",
    response_model=SensorDataResponse
)
def create_sensor_data(
    sensor: SensorDataCreate,
    db: Session = Depends(get_db)
):
    new_data = SensorData(
        soil_moisture=sensor.soil_moisture,
        temperature=sensor.temperature,
        soil_ph=sensor.soil_ph
    )

    db.add(new_data)
    db.commit()
    db.refresh(new_data)

    return new_data

@router.get(
    "/sensor-data",
    response_model=List[SensorDataResponse]
)
def get_sensor_data(db: Session = Depends(get_db)):
    data = db.query(SensorData).order_by(SensorData.id.desc()).all()
    return data

@router.post("/simulate")
def simulate_sensor(db: Session = Depends(get_db)):
    data = generate_sensor_data()
    saved = save_sensor_data(db, data)

    return {
        "message": "Sensor data generated and saved",
        "data": {
            "id": saved.id,
            "soil_moisture": saved.soil_moisture,
            "temperature": saved.temperature,
            "soil_ph": saved.soil_ph
        }
    }

@router.get("/predict")
def predict(db: Session = Depends(get_db)):
    latest = db.query(SensorData).order_by(SensorData.id.desc()).first()

    if not latest:
        return {"error": "No data found"}

    data = {
        "soil_moisture": latest.soil_moisture,
        "temperature": latest.temperature,
        "soil_ph": latest.soil_ph
    }

    result = predict_irrigation(data)

    return {
        "sensor_data": data,
        "irrigation_needed": result
    }