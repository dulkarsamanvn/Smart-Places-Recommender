from fastapi import APIRouter,Security
from ..services.mood_mappings import MOOD_AMENITIES
from ..auth import get_current_user, oauth2scheme


router = APIRouter(prefix="",tags=["helper"])

@router.get("/mood-list-helper",status_code=200)
def mood_list_helper(
    current_user: dict = Security(lambda token=oauth2scheme: get_current_user(token))
) :
    return list(MOOD_AMENITIES.keys())
    