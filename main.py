import argparse
from datetime import datetime, timezone
import logging
import os
import sys
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

from assistant import ask_assistant  # noqa: E402
from scraper import get_last_scrape_stats, scrape_articles  # noqa: E402
from syncer import (  # noqa: E402
    get_last_save_stats,
    reset_last_save_stats,
    save_last_run,
    save_scraped_articles,
    sync_articles,
)


def configure_logging():
    log_path = Path(os.getenv("LOG_FILE", "logs/run.log"))
    log_path.parent.mkdir(parents=True, exist_ok=True)
    logging.basicConfig(
        level=os.getenv("LOG_LEVEL", "INFO"),
        format="%(asctime)s [%(levelname)s] %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
        handlers=[
            logging.StreamHandler(sys.stdout),
            logging.FileHandler(str(log_path), encoding="utf-8"),
        ],
    )
    logging.getLogger("httpx").setLevel(logging.WARNING)
    logging.getLogger("httpx2").setLevel(logging.WARNING)
    logging.getLogger("httpcore").setLevel(logging.WARNING)


def _fetch_and_validate():
    articles = scrape_articles()
    min_articles = int(os.getenv("MIN_ARTICLES", "30"))
    if len(articles) < min_articles:
        raise RuntimeError(
            f"Only {len(articles)} articles were collected; minimum is {min_articles}."
        )
    return articles


def _utc_now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _try_save_last_run(payload):
    try:
        save_last_run(payload)
    except Exception as exc:
        logging.warning("Could not write last_run.json: %s", exc)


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

    if args.command == "scrape":
        articles = _fetch_and_validate()
        reset_last_save_stats()
        count = save_scraped_articles(articles)
        scrape_stats = get_last_scrape_stats()
        save_stats = get_last_save_stats()
        logging.info(
            "SCRAPE SUMMARY | articles_saved=%d succeeded=%d failed=%d skipped=%d (drafts=%d duplicates=%d empty=%d)",
            count,
            count,
            scrape_stats.get("failed", 0) + save_stats.get("failed", 0),
            scrape_stats.get("skipped", 0) + save_stats.get("skipped", 0),
            scrape_stats.get("skipped_drafts", 0),
            scrape_stats.get("skipped_duplicates", 0) + save_stats.get("skipped", 0),
            scrape_stats.get("skipped_empty", 0),
        )
        return

    started_at = _utc_now()
    logging.info("========== OPTIBOT DAILY SYNC ==========")
    logging.info("Starting scraper...")
    try:
        articles = _fetch_and_validate()
        logging.info("Scraped articles: %d", len(articles))

        stats = sync_articles(articles)
        failed = stats.get("failed", 0)
        logging.info("========== SYNC SUMMARY ==========")
        logging.info("Added: %d", stats["added"])
        logging.info("Updated: %d", stats["updated"])
        logging.info("Skipped: %d", stats["skipped"])
        logging.info("Failed: %d", failed)
        logging.info(
            "Details | provider=%s deleted=%d files_embedded=%d chunks_embedded=%d vector_store_id=%s",
            stats.get("provider", "openai"),
            stats.get("deleted", 0),
            stats.get("files_embedded", 0),
            stats.get("chunks_embedded", 0),
            stats.get("vector_store_id", ""),
        )
        _try_save_last_run({
            "started_at": started_at,
            "finished_at": _utc_now(),
            "status": "failed" if failed > 0 else "success",
            "scraped": len(articles),
            "added": stats["added"],
            "updated": stats["updated"],
            "skipped": stats["skipped"],
            "deleted": stats.get("deleted", 0),
            "failed": failed,
            "provider": stats.get("provider", "openai"),
            "vector_store_id": stats.get("vector_store_id", ""),
        })
        if failed > 0:
            raise RuntimeError(f"Sync finished with {failed} failed article(s).")
        logging.info("Job completed successfully.")
    except Exception as exc:
        if "failed article(s)" not in str(exc):
            _try_save_last_run({
                "started_at": started_at,
                "finished_at": _utc_now(),
                "status": "failed",
                "error": str(exc),
            })
        raise


if __name__ == "__main__":
    try:
        main()
    except SystemExit:
        raise
    except Exception as exc:
        logging.exception("Job failed: %s", exc)
        sys.exit(1)
