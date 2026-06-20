from httpx import Client



def get_public_http_builder():
    return Client(base_url='https://api.restful-api.dev', timeout=100)