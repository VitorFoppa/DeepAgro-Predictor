import pandas as pd


def load_dataset():
    data = pd.DataFrame([
        # soil_moisture, temperature, soil_ph, irrigate
        [20, 35, 5.2, 1],
        [25, 34, 5.5, 1],
        [30, 33, 5.8, 1],
        [40, 30, 6.0, 1],
        [50, 28, 6.2, 0],
        [60, 26, 6.5, 0],
        [70, 24, 6.8, 0],
        [80, 22, 7.0, 0],
    ], columns=["soil_moisture", "temperature", "soil_ph", "irrigate"])

    return data