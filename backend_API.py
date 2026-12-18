import requests
import json


def makeConflict(latitude, max_temp): 
    if conflict > 8: 
        return "dåligt"
    elif conflict < ickeexisterande: 
        return "inget fel"
     

    for conflict in minlista: 
        if not conflict:
            continue
    

def hejKonflikt(namn, orsak, lista):
    for hittepåVariabel in lista:
        if hittepåVariabel is 5:
            "gör"
        else:
            "detta"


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
   
#def main():
#    weather_data = getWeather(55.605, 13.003) #getWeather(41.385, 2.177) 
#    daily = weather_data["daily"]
#    min_temp = daily["temperature_2m_min"]
#    max_temp = daily["temperature_2m_max"]
#    dates = daily["time"]

#    test_activities = [
#                {"id": "id_1", "name": "Hotell", "weather":["Cold", "Mild", "Warm", "Hot"]},
#                {"id": "id_2", "name": "Beach", "weather": ["Hot", "Warm"]},
#                {"id": "id_3", "name": "Museum", "weather": ["Cold"]},
#    ]
    
#    print("Väder i Malmö")

#    for i in range(len(dates)):
#        if max_temp[i] is not None and min_temp[i] is not None:
#            category = classifyWeather(max_temp[i])
            
#            print(f"{dates[i]}: Min {min_temp[i]} C, Max {max_temp[i]} C")
#            print(f"Weather category: {category}")

#            chosen_activities = filter_activities_based_on_weather(category, test_activities)
            
#            print("Activities suitable for this weather: ")
#            for activity in chosen_activities:
#                print(activity["name"])
            
#            print("")
#        else:
#            print(f"{dates[i]}: Temperature unavaileble")
#main()



#hämta aktiviteter från Visit Sweden
def get_all_activities(city):

    url = "https://data.visitsweden.com/store/search"

    query = f'public:true AND rdfType:http\\://schema.org/* AND metadata.predicate.literal.ad967f07:"{city}"'

    limit = 100
    offset = 0
    activities = []

    while offset < 58000:

        params = {
            "type": "solr",
            "query": query,
            "limit": limit,
            "offset": offset,
            "rdfFormat": "application/ld+json"
        }

        response = requests.get(url, params=params, timeout=30)
        #ger ett fel om servern svarar med ett http fel
        response.raise_for_status()

        #här omvandlas svaeret till python data och poster under resource och children hämtas
        data = response.json()
        results = data.get("resource", {}).get("children", [])

        activities.extend(results)

        #om vi får under 100 poster break annars utöka offset
        if len(results) < limit:
            break

        offset += limit

    return activities


#hitta aktivitetens information i @graph
def get_graph_data(activity):

    #hämtar grafen från aktivitetens metadata
    graph = activity.get("metadata", {}).get("@graph", [])

#här kopplas varje objekt till sitt id
    nodes = {
        item["@id"]: item
        for item in graph
        if "@id" in item
    }
    #här lokaliseras aktivitetsobjektet i grafen
    root = next(
        (
            item for item in graph
            if "schema:name" in item
            and item.get("@type") != "schema:ImageObject"
            and (
                "schema:address" in item
                or "schema:geo" in item
                or "dcterms:spatial" in item
            )
        ),
        None
    )
    #här returneras kopplingen mellan id och objekt samt aktivitetsobjekt
    return nodes, root


#hämta stad från aktivitetens adressen
def get_city_from_address(activity):

    nodes, root = get_graph_data(activity)

    if not root:
        return None
    #här hämtas adressen från objektet
    address = root.get("schema:address", {})

    #kontrollera om adressen innehåller ett id och h'mtar då adressobjektet
    if isinstance(address, dict) and "@id" in address:
        address = nodes.get(address["@id"], {})
    #om adressen är en lsita hämtas första objektet 
    if isinstance(address, list):
        address = address[0] if address else {}
    #kontrollera att adressen är en dictionary
    if isinstance(address, dict):
        city = address.get("schema:addressLocality")
        #hämtar textvärdet om staden ligger i en dictionary
        if isinstance(city, dict):
            city = city.get("@value")

        return city

    return None


#hämta koordinater
def get_coordinates(activity):

    nodes, root = get_graph_data(activity)

    if not root:
        return None, None
    #hämtar aktvititetens geografiska information
    geo = root.get("schema:geo", {})
    #hämtar koordinatobjektet genom dess id om det behövs
    if isinstance(geo, dict) and "@id" in geo:
        geo = nodes.get(geo["@id"], {})
    #kontrollera att koordinatinformationen är en dictionary
    if isinstance(geo, dict):
        try:
            lat = float(geo["schema:latitude"])
            lon = float(geo["schema:longitude"])
            return lat, lon
        except (KeyError, TypeError, ValueError):
            pass

    return None, None


#filtrera aktiviteter efter stad
def search_activities(city, activities):
    #går igenom aktiviteterna så att endast den valda staden finns kvar
    return [
        activity for activity in activities
        if (get_city_from_address(activity) or "").strip().lower() == city.strip().lower()
    ]


#if __name__ == "__main__":

#    city = input("\nAnge stad: ")

#    activities = get_all_activities(city)
    #här filtreras aktiviteter utifrån stad
#    results = search_activities(city, activities)

#    print("\nAntal aktiviteter:", len(results))
    #går igenom de som finns i resultatlistan, kontrollerar att de finns, skriver ut 
    #aktivitetens id och namn
#    for activity in results:

#        nodes, root = get_graph_data(activity)

#        if root:
#            print("ID:", root.get("@id"))
#            print("Namn:", root.get("schema:name"))
#            print("Kategori:", root.get("@type"))
#            print("----------------------")


#om användaren klickar på en aktivitet ska frontend kunna anroppa denna metod
#och skicka med id:t på den ösnakde aktiviteten, och denna metod returnerar bild, kategori, namn, info om det finns
#typ med en main och
#activity_id = input("Klistra in ett ID: ")
#print(get_activity_by_id(activity_id))


def get_activity_by_id(activity_id): #parameter som i java, tar emot id
    url = "https://data.visitsweden.com/store/search"

    params = { #skapar parametrarna för att möjliggöra förfrågan till Visitsw
        "type": "solr",
        "query": f'public:true AND resource:"{activity_id}"', 
        "limit": 1,
        "rdfFormat": "application/ld+json"
    }

    response = requests.get(url, params=params, timeout=30) #get förfrågan
    response.raise_for_status() # kollar efter status kod

    #läser json svaret, söker nyckeln resources i svaret, om den saknas {}, letar efter children i resources annars []
    results = response.json().get("resource", {}).get("children", []) #ger en pyton dictionary 
    if not results:
        return None

    nodes, root = get_graph_data(results[0]) #anroppar intis metod som hanterar formatet @graph

    if not root:
        return None

    #TA BORT DETTA ELLER KALLA JSONIFY
    return { #skapa en dictionary med alölt från roten
        "name": root.get("schema:name"), 
        "info": root.get("schema:description"),
        "image": root.get("schema:image"),
        "category": root.get("@type"),
    }


def classifyActivity(category):
    if category == "schema:LodgingBusiness": # bara vinter eller alla?
        return "Accomodation"
    elif category == "schema:FoodEstablishment": #alla årstider?
        return "Food"
    elif category == "schema:Place": # mild, warm, hot
        return "Attraction"
    elif category == "schema:Store": # mild eller cold
        return "Shopping"
    elif category == "schema:Event": #warm, hot, mild
        return "Event"
    elif category == "schema:Trip": #mild, warm 
        return "Outdoors"
    else:
        return "Other"

GROUP_WEATHER = {
    "Accomodation": ["Cold", "Mild", "Warm", "Hot"],
    "Food": ["Cold", "Mild", "Warm", "Hot"],
    "Attraction": ["Mild", "Warm", "Hot"],
    "Shopping": ["Cold", "Mild"],
    "Event": ["Mild", "Warm", "Hot"],
    "Outdoors": ["Mild", "Warm", "Hot"],
    "Other": ["Cold", "Mild", "Warm", "Hot"],
}

def get_text(value): 
    if isinstance(value, dict):
        return value.get("@value")
    return value


def weather_lable(activity_list):
    activities = []
    for activity in activity_list: 
        nodes, root = get_graph_data(activity)
        if not root:
            continue
        
        category = root.get("@type")
        if isinstance(category, list):
            category = category[0] if category else None


        group = classifyActivity(category)
        weather = GROUP_WEATHER.get(group, [])

        activities.append({
            "id": root.get("@id"),
            "name": get_text(root.get("schema:name")),
            "group": group,
            "weather": weather,
        })
    return activities

def get_activities_for_day(city, date, latitude, longitude):
    
    if latitude is None or longitude is None: 
        return [ ]


    activities = get_all_activities(city)
    activities = search_activities(city, activities)

    if not activities:
        return[ ]

    weather_data = getWeather(latitude, longitude)
    daily = weather_data["daily"]

    if date not in daily["time"]:
        return [ ]

    day_index = daily["time"].index(date)
    max_temp = daily["temperature_2m_max"][day_index]

    if max_temp is None: 
        return [ ]

    weather_category = classifyWeather(max_temp)

    activities_with_weather = weather_lable(activities)

    return filter_activities_based_on_weather(
        weather_category,
        activities_with_weather
    )




