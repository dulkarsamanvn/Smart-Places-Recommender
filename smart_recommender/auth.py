from fastapi import Depends,HTTPException,status
from fastapi.responses import JSONResponse
from passlib.context import CryptContext
from datetime import datetime,timedelta
from jose import jwt
from decouple import config
from fastapi.security import OAuth2PasswordBearer

SECRET_KEY = config("SECRET_KEY")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30


pwd_context = CryptContext(
    schemes=["argon2"],
    deprecated = "auto"
)


def hash_password(password :str) :
    return pwd_context.hash(password)

def verify_password(plain : str,hashed : str) :
    return pwd_context.verify(plain,hashed)


def create_access_token(data : dict,expires_delta = ACCESS_TOKEN_EXPIRE_MINUTES):
    to_encode = data.copy()
    expire = datetime.now() + timedelta(minutes=expires_delta)
    to_encode.update(
        {
            "exp" : expire
        }
    )
    encoded_jwt = jwt.encode(
        to_encode,
        SECRET_KEY,
        algorithm=ALGORITHM,
    )
    return encoded_jwt
    

oauth2scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

def get_current_user(token : str = Depends(oauth2scheme)) :
    try :
        payload = jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])
        email = payload.get("sub")
        if email is None :
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid token",
                headers={"WWW-Authenticate": "Bearer"},
            )
        user = {"email" : email}
    
    except Exception :
       raise HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    
    return user
        
        