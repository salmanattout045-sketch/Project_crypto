"db88696fd3c493f7f86750e80d0e5ed2"
import os
import json
import csv
from datetime import datetime
from json import JSONDecodeError

import requests


class Project:
    def __init__(self,filename="weather.json"):
        self.filename = filename
        self.history = []

    def get_data(self):
        url="https://api.openweathermap.org/data/2.5/weather?"
        api_key="db88696fd3c493f7f86750e80d0e5ed2"
        city="paris"

        params={
            "appid": api_key,
            "lang": "en",
            "units": "metric",
            "q": city,
        }

        response = requests.get(url, params=params)
        data = response.json()


        entry={
            "date":datetime.now().strftime("%Y-%m-%d-%H-%M-%S"),
            "city":city,
            "temperature":data["main"]["temp"],
            "humidity":data["main"]["humidity"],
            "description":data["weather"][0]["description"],
            "feels_like":data["main"]["feels_like"],
            "sunrise":data["sys"]["sunrise"],
            "sunset":data["sys"]["sunset"],
        }



        if os.path.isfile(self.filename):
            try:
                with open(self.filename,"r") as f:
                    loaded_data = json.load(f)

                if isinstance(loaded_data,list):
                    self.history=loaded_data
                elif isinstance(loaded_data,dict):
                    self.history=[loaded_data]
            except JSONDecodeError:
                print("Error reading file")
                self.history=[]

        self.history.append(entry)

        with open(self.filename,"w") as f:
            json.dump(self.history,f,indent=4)

    def show_weather(self):
        if os.path.isfile(self.filename):
            try:
                with open(self.filename,"r") as f:
                    self.history = json.load(f)

                if isinstance(self.history,list) and len(self.history)>0:
                    latest=self.history[-1]
                    print("Latest weather data")
                    for key,value in latest.items():
                        print(f"{key}: {value}")
                else:
                    print("No valid history found")
            except JSONDecodeError:
                print("file corrupted")

    def get_csv(self,csv_file="my_project.csv"):

        if os.path.isfile(self.filename):
            try:
                with open(self.filename,"r") as f:
                    self.history = json.load(f)
            except JSONDecodeError:
                print("file corrupted")
        else:
            print("file corrupted")
            return

        if not isinstance(self.history,list) or len(self.history)==0:
            print("no data to show in csv")
            return

        with open(csv_file,"w",newline="",encoding="utf-8") as f:
            writer = csv.writer(f)

            writer.writerow(["date","city","temperature","humidity","feels_like","sunrise","sunset"])

            for entry in self.history:
                writer.writerow([
                    entry["date"],
                    entry["city"],
                    entry["temperature"],
                    entry["humidity"],
                    entry["feels_like"],
                    entry["sunrise"],
                    entry["sunset"],
                    ])



project = Project()
project.get_data()

project.show_weather()
project.get_csv()







