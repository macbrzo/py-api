from typing import Any
from urllib.parse import urljoin

import requests


class ApiClient:
    def __init__(self, *, base_url: str) -> None:
        self.base_url = base_url
        self.session = requests.Session()

    def get(self, endpoint: str, **kwargs: Any) -> requests.Response:
        return self._request("GET", endpoint, **kwargs)

    def post(self, endpoint: str, **kwargs: Any) -> requests.Response:
        return self._request("POST", endpoint, **kwargs)

    def delete(self, endpoint: str, **kwargs: Any) -> requests.Response:
        return self._request("DELETE", endpoint, **kwargs)

    def _request(self, method: str, endpoint: str, **kwargs: Any) -> requests.Response:
        url = urljoin(self.base_url, endpoint)
        return self.session.request(method, url, **kwargs)
