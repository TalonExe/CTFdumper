from CTFDUMP.api.client import CTFdClient


def list_challenges(client: CTFdClient) -> list[dict]:
    """Fetch the challenge list. Returns stubs (no files/flags detail)."""
    data = client.get("/api/v1/challenges")
    return data.get("data", [])


def get_challenge(client: CTFdClient, challenge_id: int) -> dict:
    """Fetch full detail for a single challenge including files and hints."""
    data = client.get(f"/api/v1/challenges/{challenge_id}")
    return data.get("data", {})