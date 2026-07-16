from httpx import Client

def get_public_http_client():
    return Client(base_url='https://api.restful-api.dev', timeout=100, headers= {
        'Content-Type': 'application/json',
        'x-api-key': 'a9d1f252-b39f-4c2c-af87-4c296695eb11'
    })