import argparse
import logging
import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

from assistant import ask_assistant  # noqa: E402
from scraper import scrape_articles  # noqa: E402
from syncer import save_scraped_articles, sync_articles  # noqa: E402


def configure_logging():
    Path("logs").mkdir(exist_ok=True)
    logging.basicConfig(
        level=os.getenv("LOG_LEVEL", "INFO"),
        format="%(asctime)s | %(levelname)s | %(message)s",
        handlers=[
            logging.StreamHandler(),
            logging.FileHandler("logs/run.log", encoding="utf-8"),
        ],
    )


def _fetch_and_validate():
    articles = scrape_articles()
    min_articles = int(os.getenv("MIN_ARTICLES", "30"))
    if len(articles) < min_articles:
        raise RuntimeError(
            f"Only {len(articles)} articles were collected; minimum is {min_articles}."
        )
    return articles


def main(argv=None):
    parser = argparse.ArgumentParser(description="OptiBot knowledge-base scraper and uploader")
    parser.add_argument("command", nargs="?", choices=["sync", "scrape", "ask"], default="sync")
    parser.add_argument("--question", help="Question to ask OptiBot")
    args = parser.parse_args(argv)
    configure_logging()

    if args.command == "ask":
        if not args.question:
            parser.error("--question is required with the ask command")
        print(ask_assistant(args.question))
        return

    articles = _fetch_and_validate()

    if args.command == "scrape":
        count = save_scraped_articles(articles)
        logging.info("SCRAPE SUMMARY | articles_saved=%s", count)
        return

    stats = sync_articles(articles)
    logging.info(
        "SYNC SUMMARY | provider=%s added=%s updated=%s skipped=%s deleted=%s files_embedded=%s chunks_embedded=%s vector_store_id=%s",
        stats.get("provider", "openai"),
        stats["added"],
        stats["updated"],
        stats["skipped"],
        stats["deleted"],
        stats["files_embedded"],
        stats["chunks_embedded"],
        stats["vector_store_id"],
    )


if __name__ == "__main__":
    main()
