from CTFDUMP.api.client import CTFdClient


def list_files(client: CTFdClient) -> list[dict]:
    """Fetch all files. Admin only."""
    data = client.get("/api/v1/files")
    return data.get("data", [])