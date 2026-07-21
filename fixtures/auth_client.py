import pytest
from pydantic import BaseModel, EmailStr

from Schemas.AuthenticatedRestfulApiSchemas import RegisterRequestUserSchema, RegisterResponseUserSchema
from api.private_http_builder import get_authenticated_client

class RegisteredUserFixture(BaseModel):
    request: RegisterRequestUserSchema
    response: RegisterResponseUserSchema

    @property
    def email(self)-> EmailStr:
        return self.request.email
    @property
    def password(self):
        return self.request.password
    @property
    def name(self):
        return self.request.name

@pytest.fixture
def get_auth_client():
    return get_authenticated_client()

@pytest.fixture
def registered_user(get_auth_client):
    request = RegisterRequestUserSchema()
    response = get_auth_client.register_user(request)
    return RegisteredUserFixture(request= request, response= response)