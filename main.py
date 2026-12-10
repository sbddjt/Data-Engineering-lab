from src.extract import extract_weather
from src.transform import transform_weather
from src.load import load_weather

def main():
    data = extract_weather()
    transformed_data = transform_weather(data)
    load_weather(transformed_data)

if __name__ == "__main__":
    main()