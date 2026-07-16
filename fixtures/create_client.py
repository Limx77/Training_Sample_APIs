import pytest
from api.RestFulAPIClient import get_public_restful_api_client


@pytest.fixture(scope='function')
def public_restful_api_client():
    return get_public_restful_api_client()