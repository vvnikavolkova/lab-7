import requests
import os


WEATHER_URL = "https://api.openweathermap.org/data/2.5/weather"
API_KEY = os.getenv("OPENWEATHER_API")


class OpenWeatherClient:
    def __init__(self, api_key, url):
        self.api_key = api_key
        self.url = url

    def get_weather(self, city_name):
        params = {
            "q": city_name,
            "appid": self.api_key,
            "units": "metric",     
            "lang": "ru"          
        }

        response = requests.get(self.url, params=params)

        if response.status_code != 200:
            print("Ошибка запроса:", response.status_code)
            print(response.text)
            return None

        data = response.json()

        weather_info = {
            "city": data["name"],
            "temperature": data["main"]["temp"],
            "humidity": data["main"]["humidity"],
            "pressure": data["main"]["pressure"],
            "description": data["weather"][0]["description"]
        }

        return weather_info


if __name__ == "__main__":
    client = OpenWeatherClient(API_KEY, WEATHER_URL)

    city_name = "Paris"
    weather = client.get_weather(city_name)

    if weather:
        print(f"\nПогода в городе: {weather['city']}")
        print(f"Описание: {weather['description']}")
        print(f"Температура: {weather['temperature']} °C")
        print(f"Влажность: {weather['humidity']} %")
        print(f"Давление: {weather['pressure']} гПа\n")


