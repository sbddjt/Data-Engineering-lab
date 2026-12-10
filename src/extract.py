import requests
from pprint import pprint

URL = "https://api.open-meteo.com/v1/forecast"

params = {
    "latitude": 37.5665,
    "longitude": 126.9780,
    "current": (
        "temperature_2m,"
        "relative_humidity_2m,"
        "precipitation,"
        "wind_speed_10m"
    ),
    "timezone": "UTC"
}

def extract_weather():
    response = requests.get(URL, params=params, timeout = 10)
    response.raise_for_status()
    return response.json()

if __name__ == "__main__":
    pprint(extract_weather())

    


