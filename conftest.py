import pytest

from api.client import ApiClient


@pytest.fixture(scope="session")
def api_client() -> ApiClient:
    return ApiClient(base_url="https://jsonplaceholder.typicode.com/")
