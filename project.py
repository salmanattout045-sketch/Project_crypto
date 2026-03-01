"db88696fd3c493f7f86750e80d0e5ed2"
import os
from json import JSONDecodeError
from time import strftime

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
        api_key = os.getenv("OPENWEATHER_API_KEY")
        city="Lisbon"

        params={
            "appid": api_key,
            "units": "metric",
            "q": city,
            "lang": "en",
        }
        try:
            response = requests.get(url, params=params,timeout=10)
            response.raise_for_status()
        except requests.exceptions.Timeout as e:
            print("Weather Api time finished",e)
            return
        except requests.exceptions.ConnectionError as e:
            print("weather api down, check your internet connection")
            return
        except requests.exceptions.HTTPError as e:
            print("HTTP error occured")
        except requests.exceptions.RequestException as e:
            print("Something unexpected in request went wrong"
                  "please try again later")
        try:
            data = response.json()
        except JSONDecodeError:
            print("json format is invalid")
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
        try:
            with open(self.filename,"w") as f:
                json.dump(self.history,f,indent=4)
        except PermissionError as e:
            print("weather Json permission denied")
        except OSError as e:
            print(f"weather file Os error {e}")


    def show_data(self):
        if os.path.isfile(self.filename):
            try:
                with open(self.filename,"r") as f:
                    self.history=json.load(f)
            except JSONDecodeError:
                print("JSON file is corrupted or invalid.")
                self.history = []
            except PermissionError as e:
                print("weather Json permission denied")
                return
            except OSError as e:
                print(f"weather file Os error {e}")
                return

        if isinstance(self.history,list) and len(self.history)>0:
            latest= self.history[-1]
            for key,value in latest.items():
                print(f"{key}: {value}")
        else:
            print("No valid data to show")



    def get_csv_data(self,csv_project="my_project.csv"):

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
                try:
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

                except PermissionError as e:
                    print("csv file permission denied")
                except OSError as e:
                    print("Operating system cant recognise that file")
                except csv.Error as e:
                    print("Error reading csv file")

                print("data saved successfully")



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
            except smtplib.SMTPAuthenticationError:
                print("Authentication error")
            except PermissionError as e:
                print("Email attachment denied",e)
                return
            except OSError as e:
                print("Email atachment Os error")
                return

        except smtplib.SMTPAuthenticationError:
            print("Authentication error"
                  "- check app password"
                  "-your gmail"
                  "gmail to the sender")

        except smtplib.SMTPConnectError as e :
            print("SMTP connection error",e)
        except smtplib.SMTPException as e:
            print("something with email failed",e)

        except TimeoutError as e:
            print("smtp connection timed out",e)
        except Exception as e:
            print("Something went wrong",e)

    def get_crypto(self):
        url = f"https://api.coingecko.com/api/v3/coins/bitcoin"

        try:
            response = requests.get(url,timeout=10)
            response.raise_for_status()
        except requests.exceptions.Timeout as e:
            print(" The sight timeout ran out of time",e)
        except requests.exceptions.Per as e:
            print("You dont have the permision to get to this sight",e)
        except requests.exceptions.ConnectionError as e:
            print("request Conection error",e)
        except requests.exceptions.RequestException as e:
            print("something went wrong",e)


        if response.status_code != 200:
            print("couldnt fetch data ",response.status_code)
            return

        data_crypto = response.json()

        with open("crypto_info.json","w") as f:
            json.dump(data_crypto,f,indent=4)
        try:
            crypto_entry= {
                "date":datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "coin" : data_crypto["name"],
                "market_cap" : data_crypto["market_data"]["market_cap"]['usd'],
                "price" : data_crypto["market_data"]["current_price"]['usd'],
                "rank" : data_crypto["market_cap_rank"]
            }
            return crypto_entry
        except TypeError:
            print("correct idea wrong value check if there is unessary string method")

    def save_crypto(self,crypto_entry,crypto_csv="crypto_data.csv"):
        if not crypto_entry:
            return

        file_exists= os.path.isfile(crypto_csv)


        with open(crypto_csv,"a",newline="") as f:
            writer= csv.DictWriter(f,fieldnames=crypto_entry.keys())


            if not file_exists:
                writer.writeheader()

            writer.writerow(crypto_entry)


    def show_crypto(self,crypto_entry):
        try:
            print("\n ===================================================================")
            print("crypto Dictionary dashboard")
            print(f" Coin : {crypto_entry['coin']} $")
            print(f" Market Cap : {crypto_entry['market_cap']}")
            print(f" Price : {crypto_entry['price']}")
            print(f" Rank: {crypto_entry['rank']}")
        except KeyError as e:
            print("check if that dictionary is correct",e)






if __name__ == "__main__":
    project = Project()
    crypto= project.get_crypto()
    project.save_crypto(crypto)
    project.show_crypto(crypto)
    project.get_weather_data()
    project.get_csv_data()
    sender = os.getenv("EMAIL_ADDRESS")
    password = os.getenv("EMAIL_PASSWORD")
    recipient = os.getenv("RECIPIENT_EMAIL")

    project.send_csv_email(sender, password, recipient, 'my_project.csv')



#khcq vjsz ipst ujok










