import httpx
from CTFDUMP.config import Config


class CTFdClient:
    def __init__(self, config: Config):
        self._base_url = config.base_url
        self._client = httpx.Client(
            base_url=config.base_url,
            headers={
                "Authorization": f"Token {config.token}",
                "Content-Type": "application/json",
            },
            timeout=30,
            follow_redirects=True,
        )

    def get(self, path: str, **kwargs) -> dict:
        resp = self._client.get(path, **kwargs)
        resp.raise_for_status()
        return resp.json()

    def download(self, url: str) -> bytes:
        """Download a file by its full URL. Handles both relative and absolute URLs."""
        if url.startswith("/"):
            url = self._base_url + url
        resp = self._client.get(url)
        resp.raise_for_status()
        return resp.content

    def close(self):
        self._client.close()

    def __enter__(self):
        return self

    def __exit__(self, *args):
        self.close()