CREATE TABLE IF NOT EXISTS weather_data (
    id SERIAL PRIMARY KEY,
    city VARCHAR(50) NOT NULL,
    latitude DOUBLE PRECISION NOT NULL,
    longitude DOUBLE PRECISION NOT NULL,
    weather_time TIMESTAMPTZ NOT NULL,
    temperature REAL,
    humidity INTEGER,
    precipitation REAL,
    wind_speed REAL,
    ingested_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),

    CONSTRAINT unique_city_weather_time
        UNIQUE (city, weather_time)
);