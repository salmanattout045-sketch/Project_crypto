"db88696fd3c493f7f86750e80d0e5ed2"
import os
from json import JSONDecodeError
import requests
from datetime import datetime
import json
import csv
from email.message import EmailMessage
import smtplib


class Project:
    def __init__(self,filename="weather.json"):
        self.filename = filename
        self.history=[]

    def get_weather_data(self):
        url = "https://api.openweathermap.org/data/2.5/weather?"
        api_key = "db88696fd3c493f7f86750e80d0e5ed2"
        city="Lisbon"

        params={
            "appid": api_key,
            "units": "metric",
            "q": city,
            "lang": "en",
        }
        try:
            response = requests.get(url, params=params)
            data = response.json()
        except requests.exceptions.RequestException as e:
            print("cant open HTTP request",e)
            return
        try:
            entry={
                "date":datetime.now().strftime("%Y-%m-%d-%H-%M-%S"),
                "city":city,
                "temperature":data["main"]["temp"],
                "description":data["weather"][0]["description"],
                "feels_like":data["main"]["feels_like"],
                "humidity":data["main"]["humidity"],
                "sunrise":data["sys"]["sunrise"],
                "sunset":data["sys"]["sunset"],
            }
        except (KeyError, IndexError,) as e:
            print("Unexpected API response format:", e)
            return

        if os.path.isfile(self.filename):
            try:
                with open(self.filename, "r") as f:
                    loaded_data = json.load(f)

                if isinstance(loaded_data, list):
                    self.history = loaded_data
                elif isinstance(loaded_data, dict):
                    self.history = [loaded_data]
            except JSONDecodeError:
                self.history = []
        else:
            self.history = []

        self.history.append(entry)
        with open(self.filename,"w") as f:
            json.dump(self.history,f,indent=4)

    def show_data(self):
        if os.path.isfile(self.filename):
            try:
                with open(self.filename,"r") as f:
                    self.history=json.load(f)
            except JSONDecodeError:
                print("JSON file is corrupted or invalid.")
                self.history = []
                return

        if isinstance(self.history,list) and len(self.history)>0:
            latest= self.history[-1]
            for key,value in latest.items():
                print(f"{key}: {value}")
        else:
            print("No valid data to show")



    def get_csv_data(self,csv_project="my_project.csv"):
        try:
            if os.path.isfile(self.filename):
                try:
                    with open(self.filename,"r") as f:
                        self.history=json.load(f)
                except JSONDecodeError:
                    print("Json file doesn't exist in path")


                file_exists = os.path.isfile(csv_project)

                header = ["date", "city", "temperature", "description",
                            "feels_like", "humidity", "sunrise", "sunset"]

                if not self.history:
                    print("No data available to export.")
                    return

                latest = self.history[-1]

                with open(csv_project, "a", newline="") as f:
                    writer = csv.writer(f)

                    if not file_exists:
                        writer.writerow(header)

                    writer.writerow([
                        latest["date"],
                        latest["city"],
                        latest["temperature"],
                        latest["description"],
                        latest["feels_like"],
                        latest["humidity"],
                        latest["sunrise"],
                        latest["sunset"],
                    ])

                print("data saved successfully")
        except FileNotFoundError:
            print("File doesn't exist")
        except OSError:
            print("Problem with Operating System")

        except Exception:
            print("Something Unkown went wrong")


    def send_csv_email(self,sender, password, recipient, csv_file):
        try:
            msg = EmailMessage()
            msg["From"] = sender
            msg['subject']=" Weather Data"
            msg["To"] = recipient
            msg.set_content("Csv weather data made in python.")

            with open(csv_file,"rb") as f:
                msg.add_attachment(f.read(),maintype="text",subtype="csv",filename="weather.csv")
            try:
                with smtplib.SMTP_SSL("smtp.gmail.com",465) as server:
                    server.login(sender,password)
                    server.send_message(msg)
                    print("Email sent successfully!")
                    print("how are you")
                    print("practise branch")
            except smtplib.SMTPAuthenticationError:
                print("Authentication error")


        except smtplib.SMTPException:
            print("something with email failed")
        except Exception as e:
            print("Something went wrong")



if __name__ == "__main__":
    project = Project()
    project.get_weather_data()
    project.get_csv_data()
    project.send_csv_email('salmanattout045@gmail.com', 'khcq vjsz ipst ujok','salmanattout045@gmail.com', 'my_project.csv')

#khcq vjsz ipst ujok










