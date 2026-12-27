from visitsweden_API import get_all_activities, search_activities, weather_lable
from openmeteo_API import getWeather, classifyWeather, filter_activities_based_on_weather


GROUP_TO_SV = {
    "Accomodation": "Hotell",
    "Food": "Restaurang",
    "Attraction": "Att göra",
    "Shopping": "Att göra",
    "Event": "Att göra",
    "Outdoors": "Att göra",
    "Other": "Att göra",
}


def get_activities_for_day(city, date, latitude, longitude):
    if latitude is None or longitude is None:
        return []

    activities = get_all_activities(city)
    activities = search_activities(city, activities)

    if not activities:
        return []

    weather_data = getWeather(latitude, longitude)
    daily = weather_data["daily"]

    if date not in daily["time"]:
        return []

    day_index = daily["time"].index(date)
    max_temp = daily["temperature_2m_max"][day_index]

    if max_temp is None:
        return []

    weather_category = classifyWeather(max_temp)

    activities_with_weather = weather_lable(activities)
    activities_with_weather = handle_names(activities_with_weather)
    activities_with_weather = handle_categories(activities_with_weather)

    return filter_activities_based_on_weather(
        weather_category,
        activities_with_weather
    )


def handle_names(activities):
    for activity in activities:
        name = activity["name"]
        if isinstance(name, list):
            activity["name"] = name[0]["@value"]
    return activities


def handle_categories(activities):
    for activity in activities:
        group = activity.get("group", "Other")
        activity["category"] = GROUP_TO_SV.get(group, "Att göra")
    return activities