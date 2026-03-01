import os
from json import JSONDecodeError
from datetime import datetime
import requests
import json
import csv
from email.message import EmailMessage
import smtplib


class Project:
    def __init__(self, city="placeholder_city", crypto_name="bitcoin", filename="weather.json"):
        self.filename = filename
        self.history = []
        self.city = city
        self.crypto_name = crypto_name

    # -------------------- WEATHER --------------------
    def get_weather_data(self):
        url = "https://api.openweathermap.org/data/2.5/weather?"
        api_key = os.getenv("OPENWEATHER_API_KEY")

        params = {
            "appid": api_key,
            "units": "metric",
            "q": self.city,
            "lang": "en",
        }

        try:
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
        except requests.exceptions.Timeout as e:
            print("Weather API timed out:", e)
            return
        except requests.exceptions.ConnectionError as e:
            print("Weather API connection error:", e)
            return
        except requests.exceptions.HTTPError as e:
            print("HTTP error occurred:", e)
            return
        except requests.exceptions.RequestException as e:
            print("Unexpected error with request:", e)
            return

        try:
            data = response.json()
        except json.JSONDecodeError:
            print("Invalid JSON format from API")
            return

        try:
            entry = {
                "date": datetime.now().strftime("%Y-%m-%d-%H-%M-%S"),
                "city": self.city,
                "temperature": data["main"]["temp"],
                "description": data["weather"][0]["description"],
                "feels_like": data["main"]["feels_like"],
                "humidity": data["main"]["humidity"],
                "sunrise": data["sys"]["sunrise"],
                "sunset": data["sys"]["sunset"],
            }
        except (KeyError, IndexError) as e:
            print("Unexpected API response format:", e)
            return

        # Load existing history
        if os.path.isfile(self.filename):
            try:
                with open(self.filename, "r") as f:
                    loaded_data = json.load(f)
                if isinstance(loaded_data, list):
                    self.history = loaded_data
                elif isinstance(loaded_data, dict):
                    self.history = [loaded_data]
            except json.JSONDecodeError:
                self.history = []
        else:
            self.history = []

        # Append new entry and save
        self.history.append(entry)
        try:
            with open(self.filename, "w") as f:
                json.dump(self.history, f, indent=4)
        except PermissionError as e:
            print("Weather JSON permission denied:", e)
        except OSError as e:
            print(f"Weather file OS error: {e}")

    def show_data(self):
        if os.path.isfile(self.filename):
            try:
                with open(self.filename, "r") as f:
                    self.history = json.load(f)
            except json.JSONDecodeError:
                print("JSON file is corrupted or invalid.")
                self.history = []
            except PermissionError as e:
                print("Weather JSON permission denied:", e)
                return
            except OSError as e:
                print(f"Weather file OS error: {e}")
                return

        if isinstance(self.history, list) and len(self.history) > 0:
            latest = self.history[-1]
            for key, value in latest.items():
                print(f"{key}: {value}")
        else:
            print("No valid weather data to show.")

    def get_csv_data(self, csv_project="my_project.csv"):
        if os.path.isfile(self.filename):
            try:
                with open(self.filename, "r") as f:
                    self.history = json.load(f)
            except json.JSONDecodeError:
                print("JSON file doesn't exist in path.")

        file_exists = os.path.isfile(csv_project)
        header = ["date", "city", "temperature", "description",
                  "feels_like", "humidity", "sunrise", "sunset"]

        if not self.history:
            print("No weather data available to export.")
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
            print("CSV file permission denied:", e)
        except OSError as e:
            print("Operating system can't recognize that file:", e)
        except csv.Error as e:
            print("Error reading CSV file:", e)

        print("Weather data saved successfully.")

    def send_csv_email(self, sender, password, recipient, csv_file):
        try:
            msg = EmailMessage()
            msg["From"] = sender
            msg["Subject"] = "Weather Data"
            msg["To"] = recipient
            msg.set_content("CSV weather data made in Python.")

            with open(csv_file, "rb") as f:
                msg.add_attachment(f.read(), maintype="text", subtype="csv", filename="weather.csv")

            with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
                server.login(sender, password)
                server.send_message(msg)
                print("Email sent successfully!")
        except smtplib.SMTPAuthenticationError:
            print("Authentication error: check app password or Gmail settings")
        except PermissionError as e:
            print("Email attachment denied:", e)
        except OSError as e:
            print("Email attachment OS error:", e)
        except smtplib.SMTPException as e:
            print("SMTP error:", e)
        except TimeoutError as e:
            print("SMTP connection timed out:", e)
        except Exception as e:
            print("Something went wrong sending email:", e)

    # -------------------- CRYPTO --------------------
    def get_crypto(self):
        url = f"https://api.coingecko.com/api/v3/coins/{self.crypto_name}"

        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            data_crypto = response.json()
        except requests.exceptions.HTTPError as e:
            if response.status_code == 404:
                print(f"Coin '{self.crypto_name}' not found on Coingecko.")
            else:
                print("HTTP error occurred:", e)
            return None
        except requests.exceptions.Timeout as e:
            print("Request timed out:", e)
            return None
        except requests.exceptions.ConnectionError as e:
            print("Connection error, check your internet:", e)
            return None
        except requests.exceptions.RequestException as e:
            print("Something went wrong with the request:", e)
            return None

        # If we reach here, response is OK


        # Save raw JSON (optional)
        with open("crypto_info.json", "w") as f:
            json.dump(data_crypto, f, indent=4)

        try:
            crypto_entry = {
                "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "coin": data_crypto["name"],
                "market_cap": data_crypto["market_data"]["market_cap"]["usd"],
                "price": data_crypto["market_data"]["current_price"]["usd"],
                "rank": data_crypto["market_cap_rank"],
            }
            return crypto_entry
        except (KeyError, TypeError) as e:
            print("Error parsing crypto data:", e)
            return None

    def save_crypto(self, crypto_entry, crypto_csv="crypto_data.csv"):
        if not crypto_entry:
            return

        file_exists = os.path.isfile(crypto_csv)
        with open(crypto_csv, "a", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=crypto_entry.keys())
            if not file_exists:
                writer.writeheader()
            writer.writerow(crypto_entry)

    def show_crypto(self, crypto_entry):
        if not crypto_entry:
            print("No crypto data to show.")
            return
        try:
            print("\n===================================================================")
            print("Crypto Dictionary Dashboard")
            print(f"Coin: {crypto_entry['coin']} $")
            print(f"Market Cap: {crypto_entry['market_cap']}")
            print(f"Price: {crypto_entry['price']}")
            print(f"Rank: {crypto_entry['rank']}")
        except KeyError as e:
            print("Check if that dictionary is correct:", e)

    # -------------------- CLI --------------------
    def cli_data(self):
        while True:
            pick = input("Enter choice 'crypto coin' / 'weather city' / 'exit': ").strip().lower()
            if pick == "crypto coin":
                self.crypto_name = input("Enter coin name (e.g., bitcoin, solana): ").strip().lower()
                crypto_entry = self.get_crypto()
                if crypto_entry:
                    self.save_crypto(crypto_entry)
                    self.show_crypto(crypto_entry)
                else:
                    print("Could not fetch crypto data. Try another coin.")
            elif pick == "weather city":
                self.city = input("Enter your city: ").strip()
                self.get_weather_data()
                self.show_data()
                self.get_csv_data()
            elif pick == "exit":
                break
            else:
                print("Enter a correct choice.")

    def cli_email(self,sender,password,receiver, csv_file="crypto_data.csv"):
        msg= EmailMessage()
        msg['From'] = sender
        msg['subject']= "Crypto Data"
        msg['To'] = receiver
        msg.set_content("Crypto Data from csv file")
        with open(csv_file, "rb",) as f:
            msg.add_attachment(f.read(),maintype="text",subtype="csv",filename="crypto_data.csv")

        with smtplib.SMTP_SSL("smtp.gmail.com",465) as smtp:
            smtp.login(sender,password)
            smtp.send_message(msg)
        print("crypto data send to gmail")




# -------------------- MAIN --------------------
if __name__ == "__main__":
    project = Project()
    # Optional: initial fetch (uses defaults)
    crypto = project.get_crypto()
    if crypto:
        project.save_crypto(crypto)
        project.show_crypto(crypto)

    project.get_weather_data()
    project.show_data()
    project.get_csv_data()
    sender = os.getenv("EMAIL_ADDRESS")
    password = os.getenv("EMAIL_PASSWORD")
    recipient = os.getenv("RECIPIENT_EMAIL")
    project.send_csv_email(sender,password,recipient, csv_file="my_project.csv")

    # Example: send email if needed
    # project.send_csv_email('sender@gmail.com', 'app_password','recipient@gmail.com', 'my_project.csv')

    project.cli_data()
    project.cli_email(sender,password,recipient ,csv_file="crypto_data.csv")
