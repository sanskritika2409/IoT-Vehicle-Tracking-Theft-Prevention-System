import requests

BLYNK_TOKEN = "YOUR_BLYNK_TOKEN"

def update_blynk(lat, lon):

    url = f"https://blynk.cloud/external/api/update?token={BLYNK_TOKEN}&V0={lat}&V1={lon}"

    requests.get(url)