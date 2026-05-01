import logging
from CTFDUMP.api.client import CTFdClient
from CTFDUMP.api.challenges import list_challenges, get_challenge
from CTFDUMP.models.challenge import Challenge, ChallengeFile

logger = logging.getLogger(__name__)


def _parse_file_name(url: str) -> str:
    """Extract the filename from a CTFd file URL.

    CTFd file URLs look like: /files/<hash>/filename.txt?token=...
    """
    path = url.split("?")[0]          # strip query params
    return path.rstrip("/").split("/")[-1]


def scrape(client: CTFdClient) -> list[Challenge]:
    """Fetch all visible challenges and return them as Challenge objects."""
    stubs = list_challenges(client)
    challenges = []

    for stub in stubs:
        cid = stub["id"]
        try:
            detail = get_challenge(client, cid)
        except Exception as e:
            logger.warning("Failed to fetch challenge %s: %s", cid, e)
            continue

        files = [
            ChallengeFile(name=_parse_file_name(url), url=url)
            for url in detail.get("files", [])
        ]

        challenges.append(Challenge(
            id=detail["id"],
            name=detail["name"],
            category=detail.get("category", "uncategorized"),
            description=detail.get("description", ""),
            value=detail.get("value", 0),
            solves=detail.get("solves", 0),
            difficulty=detail.get("difficulty"),
            connection_info=detail.get("connection_info") or None,
            files=files,
            raw=detail,
        ))

    logger.info("Scraped %d challenges", len(challenges))
    return challenges