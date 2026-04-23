import random
from datetime import datetime


def generate_sensor_data():
    return {
        "soil_moisture": round(random.uniform(20, 90), 2),
        "temperature": round(random.uniform(15, 40), 2),
        "soil_ph": round(random.uniform(4.5, 7.5), 2),
        "timestamp": datetime.utcnow()
    }