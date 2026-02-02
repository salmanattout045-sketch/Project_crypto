import requests
import csv
from datetime import datetime



class Currency_Bot:
    def __init__(self, base="EUR"):
        self.base = base

    def show_data(self):
        url = f"https://api.frankfurter.app/latest?from={self.base}"

        # TRY: try to connect to the API and get currency data
        try:
            response = requests.get(url, timeout=10)

            # Checks if the request failed (404, 500, etc.)
            response.raise_for_status()

            # Convert API response to Python dictionary
            data = response.json()
            return data

        # EXCEPT: handles internet issues, timeout, or API down
        except requests.exceptions.RequestException:
            print("❌ Network error: Could not connect to currency API.")
            return None

        # EXCEPT: handles invalid JSON response
        except ValueError:
            print("❌ Error: API returned invalid data.")
            return None

    def convert(self, amount, target, data):

        # TRY: try to get exchange rate and calculate result
        try:
            rate = data["rates"][target]
            return amount * rate

        # EXCEPT: handles invalid currency code
        except KeyError:
            print(f"❌ Currency '{target}' not found.")
            return None

        # EXCEPT: handles missing or broken data
        except TypeError:
            print("❌ Conversion error: Invalid data.")
            return None

    def write_to_csv(self, base, amount, target, result):

        # TRY: try to open the CSV file and write data
        try:
            with open("rates.csv", "a", newline="") as csvfile:
                writer = csv.DictWriter(
                    csvfile,
                    fieldnames=["Date", "Base", "Amount", "Target", "Result"]
                )

                # If file is empty, write headers first
                if csvfile.tell() == 0:
                    writer.writeheader()

                # Write one exchange record
                writer.writerow({
                    "Date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    "Base": base,
                    "Amount": amount,
                    "Target": target,
                    "Result": round(result, 2)
                })

        # EXCEPT: handles file permission or write errors
        except IOError:
            print("❌ File error: Could not write to rates.csv.")

    def run(self):

        # Get currency data once at program start
        data = self.show_data()

        # If API failed, stop program safely
        if data is None:
            print("Program stopped due to API error.")
            return

        while True:
            choice = input("Do you want to exchange? (y/n): ").lower()
            if choice != "y":
                print("bye")
                break

            # TRY: handle invalid number input
            try:
                amount = float(input("Enter amount you want to exchange: "))
            except ValueError:
                print("❌ Please enter a valid number.")
                continue

            target = input("Enter target currency: ").upper()

            result = self.convert(amount, target, data)

            # If conversion failed, skip this round
            if result is None:
                continue

            print(f"\nBase: {self.base}")
            print(f"Amount: {amount}")
            print(f"Target: {target}")
            print(f"Result: {result:.2f}\n")

            self.write_to_csv(self.base, amount, target, result)
            print("Saved to rates.csv\n")


currency_bot = Currency_Bot()
currency_bot.run()




















#Dictwritter: writes csv rows using column names instead of positions: so each value goes under the correct header

#fieldnames: a list that defines the name order in csv columns

# writer.writeheader: writes the column names in the first row

#if csvfile.tell() == 0:
#Checks if the file is empty by seeing if the cursor is at the start.


