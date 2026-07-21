from http import HTTPStatus
import pytest
from Schemas.AuthenticatedRestfulApiSchemas import RegisterRequestUserSchema, RegisterResponseUserSchema
from assertions.auth_client_assertions.register_user import assert_register_user
from assertions.base import assert_status_code
from assertions.schema import validate_json_schema
from fixtures.auth_client import get_auth_client

@pytest.mark.test_register_user
class TestRegisterUser:

    def test_register_user(self, get_auth_client, request = RegisterRequestUserSchema()):
        response = get_auth_client.register_user_api(request=request)
        response_data = RegisterResponseUserSchema.model_validate_json(response.text)

        assert_status_code(response.status_code, HTTPStatus.OK)
        assert_register_user(response_data, request)
        validate_json_schema(response.json(), response_data.model_json_schema())


    @pytest.mark.parametrize('request_wrong_body', [RegisterRequestUserSchema(email='1111dsadas.com'),
                                                     RegisterRequestUserSchema(password=''),
                                                     RegisterRequestUserSchema(name='')])
    def test_register_user_with_wrong_body(self, get_auth_client, request_wrong_body):
        response = get_auth_client.register_user_api(request=request_wrong_body)
        print(response)
        assert_status_code(response.status_code, HTTPStatus.BAD_REQUEST)
