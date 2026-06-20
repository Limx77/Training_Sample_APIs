from httpx import Response

from Schemas.RestFulAPISchemas import ResponseObjectsSchema, ResponseCreateObjectsSchema, \
    ResponseUpdateObjectsSchema, DeleteObjectSchema
from api.api_client import ApiClient
from api.public_http_builder import get_public_http_builder
from utilites.fake_data import fake_id, fake_request_body


class RestFulAPIClient(ApiClient):

    def get_objects_api(self) -> Response:
        return self.client.get(f"/objects/{fake_id()}")

    def get_object(self) -> ResponseObjectsSchema:
        response = self.get_objects_api()
        response.raise_for_status()
        return ResponseObjectsSchema.model_validate_json(response.text)

    def create_object_api(self)->Response:
        return self.client.post(f"/objects", json=fake_request_body().model_dump(by_alias=True))

    def create_object(self)-> ResponseCreateObjectsSchema:
        response = self.create_object_api()
        response.raise_for_status()
        return ResponseCreateObjectsSchema.model_validate_json(response.text)

    def put_object_api(self, created_user_id_by_me, headers)-> Response:
        return self.client.put(f"/objects/{created_user_id_by_me}",
                    json=fake_request_body().model_dump(by_alias=True),
                    headers=headers)

    def put_object(self, created_user_id_by_me)-> ResponseUpdateObjectsSchema:
        response = self.put_object_api(created_user_id_by_me, headers={"Content-Type": "application/json"})
        response.raise_for_status()
        return ResponseUpdateObjectsSchema.model_validate_json(response.text)

    def patch_object_api(self, created_user_id_by_me, headers)-> Response:
        return self.client.patch(f"/objects/{created_user_id_by_me}",headers=headers,
                                 json=fake_request_body().model_dump(by_alias=True, exclude_unset=True))

    def patch_object(self, created_user_id_by_me)-> ResponseUpdateObjectsSchema:
        response = self.patch_object_api(created_user_id_by_me, headers={"Content-Type": "application/json"})
        response.raise_for_status()
        return ResponseUpdateObjectsSchema.model_validate_json(response.text)

    def delete_object_api(self, created_user_id_by_me)-> Response:
        return self.client.delete(f"/objects/{created_user_id_by_me}")

    def delete_object(self, created_user_id_by_me)-> DeleteObjectSchema:
        response = self.delete_object_api(created_user_id_by_me)
        response.raise_for_status()
        return DeleteObjectSchema.model_validate_json(response.text)



def get_restful_api_client():
    return RestFulAPIClient(client=get_public_http_builder())
