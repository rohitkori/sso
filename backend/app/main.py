from __future__ import print_function
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from functools import lru_cache
from dotenv import load_dotenv
from app import models
from app.api.routes import developer, oauth, service_provider, user
from app.core.config import Settings
from app.db.database import Base, engine

Base.metadata.create_all(bind=engine)
app = FastAPI()

origins = [
    "http://localhost",
    "http://localhost:5173",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

load_dotenv()

@lru_cache
def get_settings():
    return Settings()

app.include_router(user.router, prefix="/user", tags=["user"])
app.include_router(service_provider.router, prefix="/service-provider", tags=["service-provider"])
app.include_router(developer.router, prefix="/developer", tags=["developer"])
app.include_router(oauth.router, prefix="/api", tags=["api"])
