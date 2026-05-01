import json
import logging
import re
from pathlib import Path

from jinja2 import Environment, FileSystemLoader

from CTFDUMP.models.challenge import Challenge

logger = logging.getLogger(__name__)

_TEMPLATES_DIR = Path(__file__).parent.parent / "templates"


def sanitize_name(name: str) -> str:
    """Replace filesystem-unsafe characters and strip surrounding whitespace."""
    cleaned = re.sub(r'[<>:"/\\|?*]', "-", name)
    return cleaned.strip()


def challenge_dir(output: Path, challenge: Challenge) -> Path:
    """Return the target directory for a challenge (not yet created)."""
    return output / sanitize_name(challenge.category.lower()) / sanitize_name(challenge.name)


def _unique_dir(base: Path) -> Path:
    """If base already exists, append (2), (3), … until unique."""
    if not base.exists():
        return base
    counter = 2
    while True:
        candidate = base.parent / f"{base.name} ({counter})"
        if not candidate.exists():
            return candidate
        counter += 1


def _render_readme(challenge: Challenge, base_url: str) -> str:
    env = Environment(loader=FileSystemLoader(str(_TEMPLATES_DIR)), autoescape=False)
    template = env.get_template("challenge_readme.md.j2")
    return template.render(challenge=challenge, base_url=base_url)


def write_challenges(
    challenges: list[Challenge],
    output: Path,
    base_url: str,
    *,
    save_raw: bool = False,
    download_fn=None,
) -> None:
    """
    Write each challenge to its folder.

    Args:
        challenges:   List of Challenge objects from the scraper.
        output:       Root output directory.
        base_url:     CTFd instance URL (embedded in README).
        save_raw:     If True, also write raw.json per challenge.
        download_fn:  Callable(url) -> bytes used to download files.
                      When None, file download is skipped (useful in unit tests).
    """
    seen: dict[Path, int] = {}

    for challenge in challenges:
        base = challenge_dir(output, challenge)

        # Handle duplicate names within same category
        if base in seen:
            seen[base] += 1
            target = base.parent / f"{base.name} ({seen[base]})"
        else:
            seen[base] = 1
            target = base

        target.mkdir(parents=True, exist_ok=True)
        logger.debug("Writing challenge %r to %s", challenge.name, target)

        # README
        readme = _render_readme(challenge, base_url)
        (target / "README.md").write_text(readme, encoding="utf-8")

        # Raw JSON
        if save_raw:
            (target / "raw.json").write_text(
                json.dumps(challenge.raw, indent=2, ensure_ascii=False),
                encoding="utf-8",
            )

        # Files
        if challenge.files and download_fn is not None:
            files_dir = target / "files"
            files_dir.mkdir(exist_ok=True)
            for f in challenge.files:
                try:
                    content = download_fn(f.url)
                    (files_dir / f.name).write_bytes(content)
                    logger.debug("Downloaded %s", f.name)
                except Exception as e:
                    logger.warning("Failed to download %s: %s", f.name, e)