import paho.mqtt.client as mqtt
import json

BROKER = "broker.hivemq.com"
TOPIC = "vehicle/tracker/data"

client = mqtt.Client()

client.connect(BROKER,1883,60)

def publish_location(lat, lon, speed, alert):

    payload = {
        "latitude": lat,
        "longitude": lon,
        "speed": speed,
        "alert": alert
    }

    client.publish(
        TOPIC,
        json.dumps(payload)
    )