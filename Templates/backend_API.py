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
def classifyWeather(max_temp):
    if max_temp<10: 
        return "Cold"
    elif max_temp<17:  
        return "Mild"
    elif max_temp<23:  
        return "Warm"
    else:
        return "Hot"
def main():
    weather_data = getWeather(41.385, 2.177) #getWeather(55.605, 13.003)
    daily = weather_data["daily"]
    min_temp = daily["temperature_2m_min"]
    max_temp = daily["temperature_2m_max"]
    dates = daily["time"]

    print("Väder i Malmö")
    for i in range(len(dates)):
        if max_temp[i] is not None and min_temp[i] is not None:
            category = classifyWeather(max_temp[i])
            print(f"{dates[i]}: Min {min_temp[i]} C, Max {max_temp[i]} C")
            print(f"Weather category: {category}")
            print(f"")
        else:
            print(f"{dates[i]}: Temperature unavaileble")
main()

#Racils del

















































#//Intis del



















































