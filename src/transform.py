from datetime import datetime, timezone

def transform_weather(data):
    current = data["current"]

    result = {
        "city": "Seoul",
        "latitude": data["latitude"],
        "longitude": data["longitude"],
        "weather_time": datetime.fromisoformat(current["time"]).replace(tzinfo=timezone.utc),
        "temperature": current["temperature_2m"],
        "humidity": current["relative_humidity_2m"],
        "precipitation": current["precipitation"],
        "wind_speed": current["wind_speed_10m"]
    }

    return result

if __name__ == "__main__":
    from extract import extract_weather
    from pprint import pprint

    data = extract_weather()
    result = transform_weather(data)

    pprint(result)