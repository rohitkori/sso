from datetime import datetime
from typing import List

from pydantic import BaseModel


class DeveloperLoginSchema(BaseModel):
    email: str
    password: str


class GetDeveloperKeysSchema(BaseModel):
    id: int
    name: str
    created_at: datetime
    client_id: str
    client_secret: str
    redirect_url: str
    is_verified: bool
    scopes: List[str]


class GetDeveloperDetailsSchema(BaseModel):
    id: int
    roll_no: str
    first_name: str
    last_name: str
    email: str
    phone_number: str
    is_verified: bool


class GetAllScopesSchema(BaseModel):
    id: int
    scope: str
