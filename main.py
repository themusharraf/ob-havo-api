import os
import requests
from dotenv import load_dotenv

load_dotenv()
kalit = os.getenv("API_KEY")

url = "https://api.openweathermap.org/data/2.5/weather"


def get_weather(city):
    parametr = {"q": f"{city}", "appid": kalit, "units": "metric"}
    surov = requests.get(url=url, params=parametr, timeout=10)
    data = surov.json()
    print(f"{data["name"]} {data["main"]["temp"]} C")
    print(f"Namlik: {data["main"]["humidity"]}")
    print(f"Holati: {data["weather"][0]["description"]}")

get_weather("astana")