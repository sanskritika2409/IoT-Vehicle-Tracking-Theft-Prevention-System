import random

class GPSDataSimulator:

    def __init__(self):

        self.lat = 26.8467
        self.lon = 80.9462

    def get_location(self):

        self.lat += random.uniform(-0.001, 0.001)
        self.lon += random.uniform(-0.001, 0.001)

        speed = random.randint(0, 80)

        return round(self.lat, 6), round(self.lon, 6), speed