import csv
from json import JSONDecodeError
from datetime import datetime
import os

import requests
import json
url=f"https://api.coingecko.com/api/v3/coins/solana"
try:
    response = requests.get(url,timeout=10)
    data = response.json()
    response.raise_for_status()
except requests.exceptions.Timeout as e:
    print("HTTP request timed out",e)
except requests.exceptions.ConnectionError as e :
    print("Connection error from the server",e)
except requests.exceptions.HTTPError as e:
    print("HTTP request failed",e)
except requests.exceptions.RequestException as e:
    print("something went wrong",e)

try:
    with open("crypto_data.json","w") as f:
        json.dump(data,f,indent=4)
except JSONDecodeError:
    print("json is invalid")

print(f" Name of coin is {data['name']}"
      f" Market cap of the coin is : {data['market_data']['market_cap']['usd']}\n"
      f" price of the coin is : {data['market_data']['current_price']['usd']}\n"
      f" Rank of the coin is : {data['market_cap_rank']}\n")


url="https://api.openweathermap.org/data/2.5/weather?"
api=os.getenv("OPENWEATHER_API_KEY")
city= "Paris"
params= {
    "appid": api,
    "q":city,
    "lang": "en",
    "units": "metric"
}

try:
    response= requests.get(url,params=params,timeout=10)
    response.raise_for_status()
    weather_data = response.json()
except requests.exceptions.Timeout as e:
    print("HTTP request timed out",e)
except requests.exceptions.ConnectionError as e :
    print("Connection error from the server",e)
except requests.exceptions.HTTPError as e:
    print("HTTP request failed",e)
except requests.exceptions.RequestException as e:
    print("something went wrong",e)


try:
    with open("weather-info-practice.json","w") as f:
        json.dump(weather_data,f,indent=4)
except JSONDecodeError as e:
    print("json is invalid",e)
except FileNotFoundError:
    print("file does not exist")

entry = {
    "date": datetime.now().strftime("%Y-%m-%d-%H-%M-%S"),
    "city": city,
    "temperature": weather_data["main"]["temp"],
    "description": weather_data["weather"][0]["description"],
    "feels_like": weather_data["main"]["feels_like"],
    "humidity": weather_data["main"]["humidity"],
    "sunrise": weather_data["sys"]["sunrise"],
    "sunset": weather_data["sys"]["sunset"],
}

if os.path.isfile("weather-info-practice.json"):
    fieldnames = ["date","city","temperature","description","feels_like","humidity","sunrise","sunset"]
    file_exists = os.path.isfile("weather-info-practice.csv")
    with open("weather-info-practice.csv","a",newline="") as f:
        writer = csv.DictWriter(f,fieldnames=fieldnames)
        if not file_exists:
            writer.writeheader()
        writer.writerow(entry)



