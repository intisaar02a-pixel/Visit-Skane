#Lena
















































#Racils del

















































#Intis del
import requests
import json

def get_all_activities(city):

    url = "https://data.visitsweden.com/store/search"

    #hämta alla publicerade aktiviteter med schem.orgtype
    query = f'public:true AND rdfType:http\\://schema.org/* AND metadata.predicate.literal.ad967f07:"{city}"'

    limit = 100
    offset = 0
    all_activities = []

    while offset < 58000:

        params = {
            "type": "solr",
            "query": query,
            "limit": limit,
            "offset" : offset,
            "rdfFormat": "application/ld+json"

        }

        response = requests.get(url, params=params, timeout=30)
        response.raise_for_status()

        data = response.json()
        

        activities = data.get("resource", {}).get("children", [])

       

        all_activities.extend(activities)

        print("Antal hämtade poster:", len(all_activities))

        if len(activities) < limit:
            break

        offset += limit

    return all_activities

def save_activities_to_file(city):

    activities = get_all_activities(city)

    with open("visitsweden_activities.json", "w", encoding="utf-8") as file:
        json.dump(activities, file, ensure_ascii=False, indent=2)

    print("Antal sparade aktiviteter:", len(activities))


def load_activities_from_file():

    with open("visitsweden_activities.json", "r", encoding="utf-8") as file:
        activities = json.load(file)

    return activities

# Hitta rätt objekt i aktivitetens @graph
def get_graph_data(activity):

    graph = activity.get("metadata", {}).get("@graph", [])

    # Skapa en koppling mellan ID och objekt
    nodes = {
        item["@id"]: item
        for item in graph
        if "@id" in item
    }

    # Hitta själva aktivitetsobjektet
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

    return graph, nodes, root

    #Hitta stad från aktivitetens adress
def get_city_from_address(activity):

    graph, nodes, root = get_graph_data(activity)

    if not root:
        return None

    address = root.get("schema:address", {})

    # Hämta adressobjektet genom dess ID
    if isinstance(address, dict) and "@id" in address:
        address = nodes.get(address["@id"], {})

    if isinstance(address, list):
        address = address[0] if address else {}

    if isinstance(address, dict):

        city = address.get("schema:addressLocality")

        if isinstance(city, dict):
            city = city.get("@value")

        if city:
            return city

    return None

#Hämta koordinater från aktiviteten
def get_coordinates(activity):

    graph, nodes, root = get_graph_data(activity)

    if not root:
        return None, None

    geo = root.get("schema:geo", {})

    # Hämta koordinatobjektet genom dess ID
    if isinstance(geo, dict) and "@id" in geo:
        geo = nodes.get(geo["@id"], {})

    if isinstance(geo, dict):

        lat = geo.get("schema:latitude")
        lon = geo.get("schema:longitude")

        try:
            if lat is not None and lon is not None:
                return float(lat), float(lon)

        except (TypeError, ValueError):
            pass

    return None, None

 


def search_activities(city):

    activities = load_activities_from_file()

    result = []

    for activity in activities:

        activity_city = get_city_from_address(activity)

        if activity_city and activity_city.strip().lower() == city.strip().lower():
            result.append(activity)

    return result



def test_activities():

    activities = load_activities_from_file()
    print("\n--- EXEMPEL PÅ EN AKTIVITET ---")

    print(json.dumps(
        activities[0],
        indent=2,
        ensure_ascii=False
    )[:10000])

    with_city = 0
    with_coordinates = 0
    without_city = 0
    without_both = 0

    for activity in activities:

        city = get_city_from_address(activity)
        lat, lon = get_coordinates(activity)

        if city:
            with_city += 1
        else:
            without_city += 1

        if lat is not None and lon is not None:
            with_coordinates += 1

        if not city and lat is None:
            without_both += 1

    print("\n--- TESTRESULTAT ---")
    print("Totalt antal aktiviteter:", len(activities))
    print("Aktiviteter med stad:", with_city)
    print("Aktiviteter med koordinater:", with_coordinates)
    print("Aktiviteter utan stad:", without_city)
    print("Aktiviteter utan stad och koordinater:", without_both)



    print("\n--- EXEMPEL PÅ STÄDER ---")

    cities = set()

    for activity in activities:
        city = get_city_from_address(activity)

        if city:
            cities.add(city)

    print(sorted(cities))


if __name__ == "__main__":

    city = input("\nAnge stad: ")

    save_activities_to_file(city)

    activities = search_activities(city)

    print("\nAntal aktiviteter:", len(activities))

    for activity in activities:

        graph, nodes, root = get_graph_data(activity)

        if root:
            print(root.get("schema:name"))













































