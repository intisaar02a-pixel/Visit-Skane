#Lena
















































#Racils del

















































#Intis del
import requests

def get_all_activities():

    url = "https://data.visitsweden.com/store/search"

    #hämta alla publicerade aktiviteter med schem.orgtype
    query = "public:true AND rdfType:http\\://schema.org/*"

    limit = 100
    offset = 0
    all_activities = []

    while offset < 1000:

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

        for activity in activities[:3]:
            print(activity.get("metadata", {}).get("@graph"))

        all_activities.extend(activities)

        print("Antal hämtade poster:", len(all_activities))

        if len(activities) < limit:
            break

        offset += limit

    return all_activities


















































