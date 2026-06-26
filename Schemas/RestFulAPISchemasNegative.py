from pydantic import BaseModel


class GetObjectResponse(BaseModel):
    error: str