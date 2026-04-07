from fastapi import FastAPI
from .database import Base,engine
from .routers import places, user,helpers
from fastapi.middleware.cors import CORSMiddleware

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins = [
        "http://localhost:5173/",
        "http://127.0.0.1:5173/",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(user.router)
app.include_router(places.router)
app.include_router(helpers.router)
