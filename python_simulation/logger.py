import pandas as pd
import os
from datetime import datetime

class VehicleLogger:

    def __init__(self):

        self.file = "data/vehicle_history.csv"

        if not os.path.exists(self.file):

            df = pd.DataFrame(
                columns=[
                    "Timestamp",
                    "Latitude",
                    "Longitude",
                    "Speed",
                    "Alert"
                ]
            )

            df.to_csv(self.file, index=False)

    def log(self, lat, lon, speed, alert):

        data = {
            "Timestamp": datetime.now(),
            "Latitude": lat,
            "Longitude": lon,
            "Speed": speed,
            "Alert": alert
        }

        df = pd.DataFrame([data])

        df.to_csv(
            self.file,
            mode="a",
            header=False,
            index=False
        )