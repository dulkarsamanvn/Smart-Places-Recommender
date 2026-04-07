from fastapi import APIRouter,Depends,Security
from ..auth import get_current_user,oauth2scheme
from ..services.fetch_places import fetch_places,format_places_data,haversine
from ..services.mood_mappings import MOOD_AMENITIES
from ..schemas import MoodRecommender

router = APIRouter(prefix="/place",tags=["place"])


@router.post('/mood',status_code=200)
def place_recommender(
    payload : MoodRecommender,
    current_user: dict = Security(lambda token=oauth2scheme: get_current_user(token))
) :
    mood_input = payload.mood.lower()

    if mood_input not in MOOD_AMENITIES :
        return {"message" : "Unsupported Mood"}
    
    places = MOOD_AMENITIES[mood_input]
    
    fetch_places_data = fetch_places(
        lat = payload.lat,
        lon = payload.lon,
        places = places
    )

    formatted_places_data = format_places_data(
        fetch_places_data
    )

    for p in formatted_places_data :
        p["distance_km"] = haversine(
            payload.lat,
            payload.lon,
            p["lat"],
            p["lon"]
        )
    
    formatted_places_data.sort(key=lambda x : x["distance_km"])

    return {
        "mood" : mood_input,
        "count" : len(formatted_places_data),
        "places" : formatted_places_data
    }


