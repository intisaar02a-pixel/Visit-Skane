import requests
import json

url = "https://api.open-meteo.com/v1/forecast"

weather_parameters = {
    "latitude": 55.605,
    "longitude": 13.003,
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
print(response.json())





















///Racils del

















































//Intis del



















































