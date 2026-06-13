from geopy.distance import geodesic

class Geofence:

    def __init__(self, center_lat, center_lon, radius):

        self.center = (center_lat, center_lon)
        self.radius = radius

    def is_inside(self, lat, lon):

        current = (lat, lon)

        distance = geodesic(self.center, current).meters

        return distance <= self.radius