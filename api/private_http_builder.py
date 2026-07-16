from httpx import Client
from Schemas.AuthenticatedRestfulApiSchemas import RegisterRequestUserSchema
from api.Authenticated_client import AuthenticatedClientRestfulAPI
from api.public_http_builder import get_public_http_client


def get_private_http_client():
    authenticated_client = AuthenticatedClientRestfulAPI(get_public_http_client())
    register_user_response = authenticated_client.register_user(RegisterRequestUserSchema())
    return Client(base_url='https://api.restful-api.dev', timeout= 100,
                  headers= {
                      'Content-Type': 'application/json',
                      'x-api-key': 'a9d1f252-b39f-4c2c-af87-4c296695eb11',
                      'Authorization': f'Bearer {register_user_response.token}'
                  })

def get_authenticated_client():
    return AuthenticatedClientRestfulAPI(get_private_http_client())


