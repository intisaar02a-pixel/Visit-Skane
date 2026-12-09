import json
from backend_API import get_all_activities

activities = get_all_activities()

for activity in activities:
    graph = activity.get("metadata", {}).get("@graph", [])

    for item in graph:
        spatial = item.get("dcterms:spatial", {})

        if isinstance(spatial, dict):
            if spatial.get("@id") == "http://data.visitsweden.com/region/skane":
                print("\nHITTAT BESÖKSMÅL I SKÅNE:")

                print("Namn:", item.get("schema:name"))
                print("Typ:", item.get("@type"))
                print("Region:", spatial)
                break

print("\nTotalt antal poster:", len(activities))

if activities:
    print("\nFörsta posten:")
    print(json.dumps(
        activities[0],
        indent=4,
        ensure_ascii=False
    ))
else:
        print("Inga poster hittades")