import requests
import json

def getWeather(latitude, longitude):
    url = "https://api.open-meteo.com/v1/forecast"

    weather_parameters = {
        "latitude": latitude,
        "longitude": longitude,
        "forecast_days": 16,
        "daily": ["weather_code", "temperature_2m_max", "temperature_2m_min"]
    }

    headers = {
        "Accept": "application/json"
    }
    response = requests.get(
        url,
        headers=headers,
        params = weather_parameters
    )

    data = response.json()
    return data

def main():
    weather_data = getWeather(55.605, 13.003)
    daily = weather_data["daily"]
    min_temp = daily["temperature_2m_min"]
    max_temp = daily["temperature_2m_max"]
    dates = daily["time"]

    print("Väder i Malmö")
    for i in range(len(dates)):
        print(f"{dates[i]}: Min {min_temp[i]} C, Max {max_temp[i]} C")

main()














#Racils del

















































#//Intis del



















































