from typing import Any

from requests import Response

from api.client import ApiClient
from models.post import PostPayload

type PostInput = PostPayload | dict[str, Any]


class PostService:
    def __init__(self, *, client: ApiClient) -> None:
        self.client = client

    def get_post(self, post_id: int, raise_for_status: bool = False) -> Response:
        response = self.client.get(f"posts/{post_id}")
        if raise_for_status:
            response.raise_for_status()

        return response

    def get_posts(self, user_id: int, raise_for_status: bool = False) -> Response:
        response = self.client.get("posts", params={"userId": user_id})
        if raise_for_status:
            response.raise_for_status()

        return response

    def create_post(self, payload: PostInput, raise_for_status: bool = False) -> Response:
        if isinstance(payload, PostPayload):
            json_data = payload.model_dump(by_alias=True)
        else:
            json_data = payload

        response = self.client.post("posts", json=json_data)
        if raise_for_status:
            response.raise_for_status()

        return response
