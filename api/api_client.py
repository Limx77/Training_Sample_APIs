from typing import Any

from httpx import Client, URL, QueryParams, Response


class ApiClient:
    def __init__(self, client: Client):
        self.client = client


    def get(self, url: URL| str, params: QueryParams | None = None) -> Response:
        return self.client.get(url, params=params)

    def post(self, url: URL| str, **kwargs: Any) -> Response:
        return self.client.post(url, **kwargs)

    def put(self, url: URL| str, **kwargs: Any) -> Response:
        return self.client.put(url, **kwargs)

    def patch(self, url: URL| str, **kwargs: Any) -> Response:
        return self.client.patch(url, **kwargs)

    def delete(self, url: URL| str, **kwargs: Any) -> Response:
        return self.client.delete(url, **kwargs)