import pytest
from http import HTTPStatus
from Schemas.RestFulAPISchemas import ResponseCreateObjectsSchema, ResponseObjectsSchema, ResponseUpdateObjectsSchema
from assertions.base import assert_status_code
from assertions.create_object import assert_create_object_response
from assertions.get_object import assert_get_object
from assertions.schema import validate_json_schema
from assertions.update_object import assert_update_object

@pytest.mark.smoke
class TestCRUD:
    def test_create_object(self, api_client):
        response = api_client.create_object_api()
        response_data = ResponseCreateObjectsSchema.model_validate_json(response.text)

        assert_status_code(response.status_code, HTTPStatus.OK)
        assert_create_object_response(response_data)

        validate_json_schema(response.json(), response_data.model_json_schema())



    def test_get_object(self, api_client):
        created = api_client.create_object()
        response = api_client.get_objects_api(created.id)
        response_data = ResponseObjectsSchema.model_validate_json(response.text)

        assert_status_code(response.status_code, HTTPStatus.OK)
        assert_get_object(response_data, created)

        validate_json_schema(response.json(), response_data.model_json_schema())


    def test_update_object(self, api_client):
        created = api_client.create_object()
        response = api_client.update_object_api(created.id)
        response_data = ResponseUpdateObjectsSchema.model_validate_json(response.text)

        assert_status_code(response.status_code, HTTPStatus.OK)
        assert_update_object(created, response_data)

        validate_json_schema(response.json(), response_data.model_json_schema())

    #
    #
    # def test_patch_object(api_client):
    #     created = api_client.create_object()
    #
    #     patched = api_client.patch_object(created.id)
    #
    #     assert patched.id == created.id
    #
    #
    # def test_delete_object(api_client):
    #     created = api_client.create_object()
    #
    #     deleted = api_client.delete_object(created.id)
    #
    #     assert "deleted" in deleted.message.lower()