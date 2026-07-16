from httpx import Response
from pydantic import BaseModel

from Schemas.AuthParamsSchemas import BaseParamsWithJWT, GetObjectsOfCollection, AddObjectToCollection, \
    ReplaceObjectByNew, PatchObjectsOfCollection, DeleteObjectFromCollection
from Schemas.AuthenticatedRestfulApiSchemas import RegisterRequestUserSchema, RegisterResponseUserSchema, \
    LoginRequestUserSchema, LoginResponseUserSchema, CollectionsResponseSchema, ResponseCollectionObjectsSchema, \
    RequestAddObjectSchema, ResponseAddObjectSchema, RequestPatchObjectsOfCollectionSchema, ResponseDeleteObjectSchema
from api.api_client import ApiClient


class AuthenticatedClientRestfulAPI(ApiClient):

    @staticmethod
    def _prepare_params(
            params: BaseModel | None = None,
            exclude: set[str] | None = None
    ) -> dict:

        if params is None:
            return {}

        return params.model_dump(
            by_alias=True,
            exclude=exclude,
            exclude_none=True,
        )

    @staticmethod
    def _prepare_request(request: BaseModel) -> dict:
        return request.model_dump(by_alias=True, exclude_none=True)

    def register_user_api(self, request: RegisterRequestUserSchema) -> Response:
        return self.post('/register', json=self._prepare_request(request))

    def register_user(self, request: RegisterRequestUserSchema) -> RegisterResponseUserSchema:
        response = self.register_user_api(request)
        return RegisterResponseUserSchema.model_validate_json(response.text)

    def login_user_api(self, request: LoginRequestUserSchema) -> Response:
        return self.post('/login', json=self._prepare_request(request))

    def login_user(self, request: LoginRequestUserSchema) -> LoginResponseUserSchema:
        response = self.login_user_api(request)
        return LoginResponseUserSchema.model_validate_json(response.text)

    def get_collections_api(self, params: BaseParamsWithJWT | None = None) -> Response:
        return self.get('/collections', params=self._prepare_params(params))

    def get_collections(self, params: BaseParamsWithJWT | None = None) -> CollectionsResponseSchema:
        response = self.get_collections_api(params)
        return CollectionsResponseSchema.model_validate_json(response.text)

    def get_objects_of_collection_api(self, params: GetObjectsOfCollection) -> Response:
        return self.get(f'/collections/{params.collection_name}/objects', params=self._prepare_params(params, exclude={'collection_name'}))

    def get_objects_of_collection(self, params: GetObjectsOfCollection) -> ResponseCollectionObjectsSchema:
        response = self.get_objects_of_collection_api(params)
        return ResponseCollectionObjectsSchema.model_validate_json(response.text)

    def add_object_to_collection_api(self, params: AddObjectToCollection, request: RequestAddObjectSchema) -> Response:
        return self.post(f'/collections/{params.collection_name}/objects', json=self._prepare_request(request), params=self._prepare_params(params, exclude={'collection_name'}))

    def add_object_to_collection(self, params: AddObjectToCollection, request: RequestAddObjectSchema) -> ResponseAddObjectSchema :
        response = self.add_object_to_collection_api(params, request)
        return ResponseAddObjectSchema.model_validate_json(response.text)

    def replace_object_by_new_api(self, params: ReplaceObjectByNew, request: RequestAddObjectSchema) -> Response:
        return self.put(f'/collections/{params.collection_name}/objects/{params.id}', json=self._prepare_request(request), params=self._prepare_params(params, exclude={'collection_name', 'id'}))

    def replace_object_by_new(self, params: ReplaceObjectByNew, request: RequestAddObjectSchema) -> ResponseAddObjectSchema:
        response = self.replace_object_by_new_api(params, request)
        return ResponseAddObjectSchema.model_validate_json(response.text)

    def patch_object_of_collection_api(self, params: PatchObjectsOfCollection, request: RequestPatchObjectsOfCollectionSchema) -> Response:
        return self.patch(f'/collections/{params.collection_name}/objects/{params.id}', json=self._prepare_request(request), params=self._prepare_params(params, exclude={'collection_name', 'id'}))

    def patch_object_of_collection(self, params: PatchObjectsOfCollection, request: RequestPatchObjectsOfCollectionSchema) -> ResponseAddObjectSchema:
        response = self.patch_object_of_collection_api(params, request)
        return ResponseAddObjectSchema.model_validate_json(response.text)

    def  delete_object_from_collection_api(self, params:DeleteObjectFromCollection) -> Response:
        return self.delete(f'/collections/{params.collection_name}/objects/{params.id}', params=self._prepare_params(params, exclude={'collection_name', 'id'}))

    def delete_object_from_collection(self, params:DeleteObjectFromCollection) -> ResponseDeleteObjectSchema:
        response = self.delete_object_from_collection_api(params)
        return ResponseDeleteObjectSchema.model_validate_json(response.text)


