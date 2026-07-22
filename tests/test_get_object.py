from http import HTTPStatus
import pytest
from Schemas.RestFulAPISchemasNegative import GetObjectResponse
from assertions.base import assert_equal
from assertions.get_object import assert_get_object_with_wrong_id
from assertions.schema import validate_json_schema


@pytest.mark.get_object_negative
class TestGetObjectNegativeResponse:

    def test_get_object_with_negative_id(self, public_restful_api_client, get_wrong_id):
        response = public_restful_api_client.get_objects_api(get_wrong_id)
        response_data = GetObjectResponse.model_validate_json(response.text)

        assert_equal(response.status_code, HTTPStatus.NOT_FOUND)
        assert_get_object_with_wrong_id(response_data, get_wrong_id)

        validate_json_schema(response.json(), response_data.model_json_schema())
