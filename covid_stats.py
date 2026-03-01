import os

import requests
import csv


class Country:
    def __init__(self, country,cases,today_cases,deaths,today_deaths,population):
        self.country = country
        self.cases = cases
        self.today_cases = today_cases
        self.deaths = deaths
        self.today_deaths = today_deaths
        self.population = population

    def __lt__(self,other):
        return self.cases < other.cases

def get_data():
    url="https://disease.sh/v3/covid-19/countries"
    try:
        response = requests.get(url)
        response.raise_for_status()
    except requests.exceptions.RequestException as e:
        print("no network for api",e)
        return []
    try:
        data = response.json()
    except ValueError as e:
        print("no data",e)
        return []

    if not data:
        print("no data to get")
        return []
    countries=[]
    for c in data:

            country=Country(
                    c["country"],
                    c["cases"],
                    c["todayCases"],
                    c["deaths"],
                    c["todayDeaths"],
                    c["population"]
            )
            countries.append(country)

    return countries




def show_data(countries):

    if not countries:
        print("no data to show")
        return []
    for c in countries:
        print(c.country,c.cases)



def csv_data(countries):
    if not countries:
        print("no data to show in csv file")
        return []
    try:
        file_exists=os.path.isfile("covid_data.csv")
        with open("covid_data.csv","w",newline="",encoding="utf-8") as csvfile:
            writer= csv.DictWriter(csvfile,fieldnames=["country","cases","todayCases","deaths","todayDeaths","population"])
            if not file_exists:
                writer.writeheader()
            for c in countries:
                writer.writerow({
                    "country":c.country,
                    "cases":c.cases,
                    "todayCases":c.today_cases,
                    "deaths":c.deaths,
                    "todayDeaths":c.today_deaths,
                    "population":c.population
                })

    except IOError as e:
        print("cant open covid_data.csv",e)




def main():
    countries = get_data()
    if not countries:
        print("no data to show")
        return []
    countries.sort(reverse=True)
    top_countries = countries[:5]
    show_data(top_countries)
    csv_data(top_countries)








if __name__ == "__main__":
    main()






