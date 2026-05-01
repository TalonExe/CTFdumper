import logging
from pathlib import Path

import typer

from CTFDUMP.config import Config
from CTFDUMP.api.client import CTFdClient
from CTFDUMP.scraper import scrape
from CTFDUMP.writer import write_challenges

logging.basicConfig(level=logging.WARNING, format="%(levelname)s: %(message)s")

app = typer.Typer(help="Scrape a CTFd instance into a local challenge workspace.")


@app.command()
def run(
    output: Path = typer.Option(
        Path("output"), "--output", "-o",
        help="Root directory to write challenges into.",
    ),
    save_raw: bool = typer.Option(
        False, "--save-raw",
        help="Also save the raw API JSON response per challenge.",
    ),
    verbose: bool = typer.Option(
        False, "--verbose", "-v",
        help="Enable verbose logging.",
    ),
):
    if verbose:
        logging.getLogger().setLevel(logging.DEBUG)

    config = Config.from_env()
    typer.echo(f"Connecting to {config.base_url} ...")

    with CTFdClient(config) as client:
        challenges = scrape(client)
        typer.echo(f"Found {len(challenges)} challenges. Writing to {output}/")
        write_challenges(
            challenges,
            output,
            config.base_url,
            save_raw=save_raw,
            download_fn=client.download,
        )

    typer.echo(f"Done. {len(challenges)} challenges written to {output}/")


if __name__ == "__main__":
    app()