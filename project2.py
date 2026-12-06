import requests

WEATHER_CODES = {
    0: "Clear sky",
    1: "Mainly clear",
    2: "Partly cloudy",
    3: "Overcast",
    45: "Fog",
    48: "Depositing rime fog",
    51: "Light drizzle",
    53: "Moderate drizzle",
    55: "Dense drizzle",
    56: "Light freezing drizzle",
    57: "Dense freezing drizzle",
    61: "Slight rain",
    63: "Moderate rain",
    65: "Heavy rain",
    66: "Light freezing rain",
    67: "Heavy freezing rain",
    71: "Slight snow",
    73: "Moderate snow",
    75: "Heavy snow",
    77: "Snow grains",
    80: "Slight rain showers",
    81: "Moderate rain showers",
    82: "Violent rain showers",
    85: "Slight snow showers",
    86: "Heavy snow showers",
    95: "Thunderstorm",
    96: "Thunderstorm with slight hail",
    99: "Thunderstorm with heavy hail",
}


def weather(city):
    print("Searching...\n")

    try:
        # Step 1: convert the city name to latitude/longitude
        geo = requests.get(
            "https://geocoding-api.open-meteo.com/v1/search",
            params={"name": city, "count": 1, "language": "en"},
            timeout=10,
        ).json()

        if "results" not in geo:
            print("City not found. Check the spelling and try again.")
            return

        place = geo["results"][0]

        # Step 2: get the current weather for that location
        data = requests.get(
            "https://api.open-meteo.com/v1/forecast",
            params={
                "latitude": place["latitude"],
                "longitude": place["longitude"],
                "current": "temperature_2m,relative_humidity_2m,wind_speed_10m,weather_code",
                "timezone": "auto",
            },
            timeout=10,
        ).json()["current"]

    except requests.exceptions.RequestException as e:
        print("Network error. Check your internet connection.")
        print(e)
        return

    location = ", ".join(
        part for part in (place["name"], place.get("admin1"), place.get("country")) if part
    )
    time = data["time"].replace("T", " ")
    info = WEATHER_CODES.get(data["weather_code"], f"Weather code {data['weather_code']}")

    print(location)
    print(time)
    print(info)
    print(f"{data['temperature_2m']}°C")
    print(f"Humidity: {data['relative_humidity_2m']}%")
    print(f"Wind: {data['wind_speed_10m']} km/h")


city = input("Enter the Name of City ->  ").strip()
weather(city)
print("\nHave a Nice Day :)")