from python_simulation.gps_simulator import GPSDataSimulator
from python_simulation.geofence import Geofence
from python_simulation.theft_detector import TheftDetector
from python_simulation.logger import VehicleLogger
from python_simulation.maps import generate_google_maps_link
from python_simulation.mqtt_client import publish_location
from python_simulation.thingspeak import send_to_thingspeak
from python_simulation.blynk import update_blynk
import time

SAFE_LAT = 26.8467
SAFE_LON = 80.9462
SAFE_RADIUS = 500

simulator = GPSDataSimulator()
geofence = Geofence(SAFE_LAT, SAFE_LON, SAFE_RADIUS)
detector = TheftDetector()
logger = VehicleLogger()

print("Vehicle Tracking System Started...\n")

while True:

    lat, lon, speed = simulator.get_location()

    inside = geofence.is_inside(lat, lon)

    alert = detector.check_theft(speed, inside)

    logger.log(lat, lon, speed, alert)

    print(f"Latitude : {lat}")
    print(f"Longitude: {lon}")
    print(f"Speed    : {speed}")
    print(f"Alert    : {alert}")

    print("-" * 40)

    time.sleep(2)
    maps_link = generate_google_maps_link(lat, lon)

    print("Google Maps:")
    print(maps_link)
    publish_location(
    lat,
    lon,
    speed,
    alert
)
    send_to_thingspeak(
    lat,
    lon,
    speed
)
    update_blynk(
    lat,
    lon
)
    
    