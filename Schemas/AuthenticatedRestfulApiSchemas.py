from typing import Any
from pydantic import BaseModel, Field, ConfigDict, RootModel, EmailStr
from utilites.fake_data import fake_email, fake_password, fake_name, fake_data


class UserSchema(BaseModel):
    id: str
    email: EmailStr
    name: str

class RegisterRequestUserSchema(BaseModel):
    email: EmailStr | str = Field(default_factory=fake_email)
    password: str = Field(default_factory=fake_password)
    name: str = Field(default_factory=fake_name)


class RegisterResponseUserSchema(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    token: str
    token_type: str = Field(alias='tokenType')
    expires_in: int = Field(alias='expiresIn')
    user: UserSchema

class LoginRequestUserSchema(BaseModel):
    email: str = Field(default_factory=fake_email)
    password: str = Field(default_factory=fake_password)

class LoginResponseUserSchema(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    token: str
    token_type: str = Field(alias='tokenType')
    expires_in: int = Field(alias='expiresIn')
    user: UserSchema

class CollectionResponseSchema(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    collection_name: str = Field(alias='collectionName')
    object_count: int = Field(alias='objectCount')

class CollectionsResponseSchema(RootModel[list[CollectionResponseSchema]]):
    pass

class ObjectSchema(BaseModel):
    id: str
    name: str
    data: dict[str, Any] | None

class ResponseCollectionObjectsSchema(RootModel[list[ObjectSchema]]):
    pass

class RequestAddObjectSchema(BaseModel):
    name: str = Field(default_factory=fake_name)
    data: dict[str, Any] | None = Field(default_factory=fake_data)

class ResponseAddObjectSchema(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    id: str
    name: str
    data: dict[str, Any] | None

class RequestPatchObjectsOfCollectionSchema(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    name: str | None = None
    data: dict[str, Any] | None = None

class ResponseDeleteObjectSchema(BaseModel):

    message: str
