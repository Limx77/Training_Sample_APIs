from pydantic import BaseModel, Field, ConfigDict


class BaseParamsWithJWT(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    auth_type: str| None = Field(alias='auth-type', default="jwt")

class GetObjectsOfCollection(BaseParamsWithJWT):

    collection_name: str = Field(alias='collectionName')

class AddObjectToCollection(BaseParamsWithJWT):

    collection_name: str = Field(alias='collectionName')

class ReplaceObjectByNew(BaseParamsWithJWT):

    collection_name: str = Field(alias='collectionName')
    id: str

class PatchObjectsOfCollection(BaseParamsWithJWT):

    collection_name: str = Field(alias='collectionName')
    id: str

class DeleteObjectFromCollection(BaseParamsWithJWT):

    collection_name: str = Field(alias='collectionName')
    id: str
    
