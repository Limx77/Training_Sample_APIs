from datetime import datetime
from typing import Optional, Any

from pydantic import BaseModel, Field, ConfigDict

class ResponseObjectsSchema(BaseModel):
        id: str
        name: str
        data: dict[str, Any] | list[Any] | None


class RequestCreateObjectsSchema(BaseModel):
    name:str
    data: dict[str, Any] | None

class ResponseCreateObjectsSchema(ResponseObjectsSchema):
    model_config = ConfigDict(populate_by_name=True)

    created_at: int = Field(alias="createdAt")

class ResponseUpdateObjectsSchema(ResponseObjectsSchema):
    model_config = ConfigDict(populate_by_name=True)

    updated_at: int = Field(alias="updatedAt")


class DataPatch(BaseModel):
    year: Optional[int] = None
    price: Optional[int] = None
    cpu_model: Optional[str] = Field(default=None, alias="CPU model")
    hard_disk_size: Optional[str] = Field(default=None, alias="Hard disk size")

class PatchObjectRequest(BaseModel):
    name: Optional[str] = None
    data: Optional[DataPatch] = None


class DeleteObjectSchema(BaseModel):
    message: str