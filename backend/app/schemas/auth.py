from pydantic import BaseModel


class LoginSchema(BaseModel):
    email: str
    password: str
    redirect_url: str
    response_type: str
    client_id: str
    state: str
    scope: str


class SessionSchema(BaseModel):
    response_type: str
    client_id: str
    state: str
    redirect_url: str
    scope: str


class Token(BaseModel):
    access_token: str
    token_type: str
    redirect_url: str


class PostTokenSchema(BaseModel):
    auth_code: str
    grant_type: str
    redirect_url: str
