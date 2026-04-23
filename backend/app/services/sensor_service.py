from sqlalchemy.orm import Session
from app.models.sensor import SensorData


def save_sensor_data(db: Session, data: dict):
    record = SensorData(
        soil_moisture=data["soil_moisture"],
        temperature=data["temperature"],
        soil_ph=data["soil_ph"]
    )

    db.add(record)
    db.commit()
    db.refresh(record)

    return record