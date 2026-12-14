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
    
def filter_activities_based_on_weather(weather_category, activities):
    chosen_activities = []
    
    for activity in activities:
        if weather_category in activity["weather"]:
            chosen_activities.append(activity)
    return chosen_activities
   
def main():
    weather_data = getWeather(55.605, 13.003) #getWeather(41.385, 2.177) 
    daily = weather_data["daily"]
    min_temp = daily["temperature_2m_min"]
    max_temp = daily["temperature_2m_max"]
    dates = daily["time"]

    test_activities = [
                {"id": "id_1", "name": "Hotell", "weather":["Cold", "Mild", "Warm", "Hot"]},
                {"id": "id_2", "name": "Beach", "weather": ["Hot", "Warm"]},
                {"id": "id_3", "name": "Museum", "weather": ["Cold"]},
    ]
    
    print("Väder i Malmö")

    for i in range(len(dates)):
        if max_temp[i] is not None and min_temp[i] is not None:
            category = classifyWeather(max_temp[i])
            
            print(f"{dates[i]}: Min {min_temp[i]} C, Max {max_temp[i]} C")
            print(f"Weather category: {category}")

            chosen_activities = filter_activities_based_on_weather(category, test_activities)
            
            print("Activities suitable for this weather: ")
            for activity in chosen_activities:
                print(activity["name"])
            
            print("")
        else:
            print(f"{dates[i]}: Temperature unavaileble")
    
    
    

main()

#Racils del

















































#//Intis del



















































