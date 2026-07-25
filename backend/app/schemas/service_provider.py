from typing import List

from pydantic import BaseModel


class CreateServiceProviderSchema(BaseModel):
    name: str
    developer_id: int
    redirect_url: str
    scopes: List[str]


class GetServiceProvidersSchema(BaseModel):
    service_provider_id: int
    client_id: str
    client_secret: str
    name: str
    redirect_url: str
    is_verified: bool
