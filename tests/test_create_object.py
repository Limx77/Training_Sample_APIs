from http import HTTPStatus
import pytest
from Schemas.RestFulAPISchemas import ResponseCreateObjectsSchema
from assertions.base import assert_status_code
from assertions.create_object import assert_create_object_without_name_response, \
    assert_create_object_without_data_response, assert_create_object_response
from assertions.schema import validate_json_schema
from test_data.create_object_data import empty_name, empty_data, massive_data


@pytest.mark.create_object_positive
class TestCreateObjectPositive:

    def test_create_object_with_empty_name(self, public_restful_api_client):
        created_object = public_restful_api_client.create_object_api(body=empty_name)
        response_data = ResponseCreateObjectsSchema.model_validate_json(created_object.text)

        assert_status_code(created_object.status_code, HTTPStatus.OK)
        assert_create_object_without_name_response(response_data)

        validate_json_schema(created_object.json(), response_data.model_json_schema())

    def test_create_object_with_empty_data(self, public_restful_api_client):
        created_object = public_restful_api_client.create_object_api(body=empty_data)
        response_data = ResponseCreateObjectsSchema.model_validate_json(created_object.text)

        assert_status_code(created_object.status_code, HTTPStatus.OK)
        assert_create_object_without_data_response(response_data)

        validate_json_schema(created_object.json(), response_data.model_json_schema())

    def test_create_object_with_body_massive(self, public_restful_api_client):
        created_object = public_restful_api_client.create_object_api(body=massive_data)
        response_data = ResponseCreateObjectsSchema.model_validate_json(created_object.text)

        assert_status_code(created_object.status_code, HTTPStatus.OK)
        assert_create_object_response(response_data)

        validate_json_schema(created_object.json(), response_data.model_json_schema())

