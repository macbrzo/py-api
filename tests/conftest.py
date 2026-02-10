import pytest

from api.services.post_service import PostService


@pytest.fixture
def post_service(api_client) -> PostService:
    return PostService(client=api_client)
