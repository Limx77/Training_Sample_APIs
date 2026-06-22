import pytest
from api.RestFulAPIClient import get_restful_api_client
from api.public_http_builder import get_public_http_builder

@pytest.fixture(scope='function')
def http_client():
    return get_public_http_builder()


@pytest.fixture(scope='function')
def api_client(http_client):
    return get_restful_api_client(client=http_client)