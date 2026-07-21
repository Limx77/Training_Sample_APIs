from http import HTTPStatus

import pytest

from Schemas.AuthenticatedRestfulApiSchemas import LoginResponseUserSchema
from assertions.auth_client_assertions.login_user import assert_login_user
from assertions.base import assert_status_code
from assertions.schema import validate_json_schema
from fixtures.auth_client import registered_user, get_auth_client

@pytest.mark.tests_login_registered_user
class TestAuthUser:

    def test_login_registered_user(self, get_auth_client, registered_user):
        response= get_auth_client.login_user_api(registered_user.request)
        response_data = LoginResponseUserSchema.model_validate_json(response.text)

        assert_status_code(response.status_code, HTTPStatus.OK)
        assert_login_user(registered_user.response, response_data)
        validate_json_schema(response.json(), response_data.model_json_schema())

