from http import HTTPStatus

import pytest

from Schemas.AuthParamsSchemas import AddObjectToCollection
from Schemas.AuthenticatedRestfulApiSchemas import RequestAddObjectSchema, ResponseAddObjectSchema
from assertions.auth_client_assertions.add_object_to_collection import assert_add_object_to_collection
from assertions.base import assert_status_code
from assertions.schema import validate_json_schema


@pytest.mark.tests_get_clients
class TestGetCollections:

    def test_add_object_to_collection(self, auth_client, registered_user,
                                      collection_name = AddObjectToCollection(),
                                      request = RequestAddObjectSchema()):
        response = auth_client.add_object_to_collection_api(collection_name, request)
        print(response.json())
        print(response.status_code)
        response_data = ResponseAddObjectSchema.model_validate_json(response.text)

        assert_status_code(response.status_code, HTTPStatus.OK)
        assert_add_object_to_collection(request, response_data)

        validate_json_schema(response.json(), response_data.model_json_schema())