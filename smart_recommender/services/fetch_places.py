import requests
import math
from decouple import config

OVERPASS_URL = config("OVERPASS_URL")

def fetch_places(
    lat:float,
    lon : float,
    places : list,
) :
    if not places :
        return []
    
    radius : int = 3000
    amentity_queries = "".join(
        f'node["amenity"="{a}"](around:{radius},{lat},{lon});'
        for a in places
    )

    query = f"""
    [out:json];
    (
    {amentity_queries}
    );
    out;
    """

    response = requests.post(
        OVERPASS_URL,
        data=query,
        timeout=30
    )
    # print("Response Status Code:", response.status_code)
    # print("Response Text (first 300 chars):", response.text[:300])

    return response.json()
    

def format_places_data(
    data
) :
    results = []

    for raw_data in data.get("elements",[]):
        tags = raw_data.get("tags",{})
        results.append(
            {
                "name" : tags.get("name"),
                "category" : tags.get("category"),
                "address" : tags.get("addr:street") or tags.get("addr:full"),
                "lat" : raw_data.get("lat"),
                "lon" : raw_data.get("lon"),
            }
        )
    
    return results

def haversine(lat1,lon1,lat2,lon2) :
    R = 6371
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)

    a = (
        math.sin(dlat / 2) ** 2
        + math.cos(math.radians(lat1))
        * math.cos(math.radians(lat2))
        * math.sin(dlon / 2) ** 2
    )

    return 2 * R * math.asin(math.sqrt(a))