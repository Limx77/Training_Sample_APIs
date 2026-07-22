import pytest
from http import HTTPStatus
from Schemas.RestFulAPISchemas import ResponseCreateObjectsSchema, ResponseObjectsSchema, ResponseUpdateObjectsSchema, \
    DeleteObjectSchema
from assertions.base import assert_status_code
from assertions.create_object import assert_create_object_response
from assertions.delete_object import assert_delete_object
from assertions.get_object import assert_get_object
from assertions.patch_object import assert_patch_object
from assertions.schema import validate_json_schema
from assertions.update_object import assert_update_object
from utilites.fake_data import fake_request_body


@pytest.mark.smoke
class TestCRUD:
    def test_create_object(self, public_restful_api_client):
        response = public_restful_api_client.create_object_api()
        response_data = ResponseCreateObjectsSchema.model_validate_json(response.text)

        assert_status_code(response.status_code, HTTPStatus.OK)
        assert_create_object_response(response_data)

        validate_json_schema(response.json(), response_data.model_json_schema())


    def test_get_object(self, public_restful_api_client):
        created = public_restful_api_client.create_object()
        response = public_restful_api_client.get_objects_api(created.id)
        response_data = ResponseObjectsSchema.model_validate_json(response.text)

        assert_status_code(response.status_code, HTTPStatus.OK)
        assert_get_object(response_data, created)

        validate_json_schema(response.json(), response_data.model_json_schema())


    def test_update_object(self, public_restful_api_client):
        created = public_restful_api_client.create_object()
        response = public_restful_api_client.update_object_api(created.id)
        response_data = ResponseUpdateObjectsSchema.model_validate_json(response.text)

        assert_status_code(response.status_code, HTTPStatus.OK)
        assert_update_object(created, response_data)

        validate_json_schema(response.json(), response_data.model_json_schema())


    def test_patch_object(self, public_restful_api_client):
        created = public_restful_api_client.create_object()
        response = public_restful_api_client.patch_object_api(created.id, fake_request_body())
        response_data = ResponseUpdateObjectsSchema.model_validate_json(response.text)

        assert_status_code(response.status_code, HTTPStatus.OK)
        assert_patch_object(created, response_data)

        validate_json_schema(response.json(), response_data.model_json_schema())


    def test_delete_object(self, public_restful_api_client):
        created = public_restful_api_client.create_object()
        response = public_restful_api_client.delete_object_api(created.id)
        response_data = DeleteObjectSchema.model_validate_json(response.text)

        assert_status_code(response.status_code, HTTPStatus.OK)
        assert_delete_object(response_data, created.id)

        validate_json_schema(response.json(), response_data.model_json_schema())

