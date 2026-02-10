from pydantic import BaseModel, ConfigDict, Field


class PostBase(BaseModel):
    title: str
    body: str
    user_id: int = Field(..., alias="userId")

    model_config = ConfigDict(populate_by_name=True)


class PostPayload(PostBase):
    pass


class PostResponse(PostBase):
    id: int
