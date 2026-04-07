from fastapi import APIRouter,Depends
from ..schemas import UserSignup,UserLogin
from ..database import session_local
from sqlalchemy.orm import Session
from ..models import UserModel
from ..auth import hash_password,verify_password,create_access_token
from fastapi.responses import JSONResponse

router = APIRouter(prefix="/auth",tags=["auth"])

def get_db() :
    db = session_local()
    try :
        yield db
    finally :
        db.close()
    
    

@router.post("/signup",status_code=201) 
def signup(user:UserSignup,db :Session = Depends(get_db) ) :
    existin_user = db.query(UserModel).filter(UserModel.email==user.email).first()
    if existin_user:
        return {"message" : "Email Already exists"}
    
    new_user = UserModel(
        name = user.name,
        email = user.email,
        password = hash_password(user.password)
    )

    db.add(new_user)
    db.commit()

    return {"message" : "User Created successfully"}


@router.post("/login",status_code=200)
def login(user:UserLogin,db:Session=Depends(get_db)):
    db_user = db.query(UserModel).filter(
        UserModel.email == user.email,
    ).first()

    if not db_user or not verify_password(user.password,db_user.password) :
        return JSONResponse(
            status_code=401,
            content={
                "message" : "Invalid Credentials"
            }
        )
    
    access_token = create_access_token(
        data={
            "sub" : db_user.email
        }
    )

    return {
        "access_token" : access_token,
        "token_type" : "bearer"
    }



