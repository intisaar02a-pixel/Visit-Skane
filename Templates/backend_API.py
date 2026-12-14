#Lena















































#Lägg detta i intis main i for loopen 
print("Grupp:", classifyActivity(root.get("@type")))





#om användaren klickar på en aktivitet ska frontend kunna anroppa denna metod
#och skicka med id:t på den ösnakde aktiviteten, och denna metod returnerar bild, kategori, namn, info om det finns
#typ med en main och  
#activity_id = input("Klistra in ett ID: ")
#print(get_activity_by_id(activity_id))

import requests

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

    return { #skapa en dictionary med alölt från roten
        "name": root.get("schema:name"), 
        "info": root.get("schema:description"),
        "image": root.get("schema:image"),
        "category": root.get("@type"),
        "group/weather": classifyActivity(root.get("@type")),
    }







def classifyActivity(category):
    if category == "schema:LodgingBussiness": # bara vinter eller alla?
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
    "Accomodation": ["Cold", "Mild"],
    "Food": ["Cold", "Mild", "Warm", "Hot"],
    "Attraction": ["Mild", "Warm", "Hot"],
    "Shopping": ["Cold", "Mild"],
    "Event": ["Mild", "Warm", "Hot"],
    "Outdoors": ["Mild", "Warm", "Hot"],
}

def filter_by_weather(activities, max_temp):
    weather = classifyWeather(max_temp)
    mathces = []

    for activity in activities: 
        nodes, root = get_graph_data(activity)

        if root: 
            group = classifyActivity(root.get("@type"))

            if weather in GROUP_WEATHER.get(group, []):
                matches.append(activity)
    return matches