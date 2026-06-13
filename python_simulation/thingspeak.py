import requests

API_KEY = "YOUR_THINGSPEAK_API_KEY"

def send_to_thingspeak(lat, lon, speed):

    url = "https://api.thingspeak.com/update"

    data = {
        "api_key": API_KEY,
        "field1": lat,
        "field2": lon,
        "field3": speed
    }

    requests.get(
        url,
        params=data
    )