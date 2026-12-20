import hashlib
import logging
import os
import re
import time
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup
from markdownify import MarkdownConverter

BASE_URL = "https://support.optisigns.com"
API_URL_EN = BASE_URL + "/api/v2/help_center/en-us/articles.json?per_page=100"
API_URL_DEFAULT = BASE_URL + "/api/v2/help_center/articles.json?per_page=100"
HEADERS = {"User-Agent": "OptiBotTakeHome/1.0 (knowledge-base sync)"}

CLUTTER_SELECTORS = [
    "nav",
    "header",
    "footer",
    "aside",
    "script",
    "style",
    "noscript",
    "iframe",
    "svg",
    "form",
    "button",
    ".article-votes",
    ".article-more-questions",
    ".article-relatives",
    ".article-attachments",
    ".article-footer",
    ".article-sidebar",
    ".article-comments",
    ".article-subscribe",
    ".sidebar",
    "#sidebar",
    ".site-header",
    ".site-footer",
    ".site-nav",
    ".navbar",
    ".breadcrumbs",
    ".share",
    ".social-links",
    ".related-articles",
    "[role=navigation]",
    "[role=banner]",
    "[role=contentinfo]",
    "[role=complementary]",
    "[role=search]",
    ".cookie-banner",
    ".advertisement",
    ".promo-banner",
    ".ad-container",
    ".ad-wrapper",
    ".sponsored",
]

AD_TOKEN_RE = re.compile(r"(^|[-_\s])ads?([-_\s]|$)|advert", re.IGNORECASE)
LANG_CLASS_RE = re.compile(r"(?:language|lang)-([a-zA-Z0-9_+-]+)")
ARTICLE_ID_RE = re.compile(r"/articles/(\d+)")
BACKTICK_RUN_RE = re.compile(r"`+")
RETRYABLE_STATUS_CODES = {408, 429}


def new_scrape_stats(source="zendesk"):
    return {
        "source": source,
        "pages_fetched": 0,
        "total_seen": 0,
        "succeeded": 0,
        "failed": 0,
        "skipped": 0,
        "skipped_drafts": 0,
        "skipped_duplicates": 0,
        "skipped_empty": 0,
    }


_LAST_SCRAPE_STATS = new_scrape_stats()


def get_last_scrape_stats():
    return dict(_LAST_SCRAPE_STATS)


def _normalize_url(url):
    value = (url or "").strip()
    if not value:
        return ""
    if value.endswith("/") and value.count("/") > 2:
        return value.rstrip("/")
    return value


def _parse_retry_after(header_value, default_delay):
    raw = (header_value or "").strip()
    if not raw:
        return default_delay
    try:
        delay = float(raw)
        return max(0.0, delay)
    except ValueError:
        return default_delay


def _prepare_stats(stats, source):
    if stats is None:
        return new_scrape_stats(source=source)
    template = new_scrape_stats(source=source)
    for key, default in template.items():
        stats.setdefault(key, default)
    stats["source"] = source
    return stats


class _CodeAwareMarkdownConverter(MarkdownConverter):
    def convert_pre(self, el, text, *args, **kwargs):
        code_el = el.find("code")
        lang = ""
        for candidate in (code_el, el):
            if candidate is None:
                continue
            classes = candidate.get("class") or []
            if isinstance(classes, str):
                classes = classes.split()
            for cls in classes:
                match = LANG_CLASS_RE.search(cls)
                if match:
                    lang = match.group(1).lower()
                    break
            if lang:
                break

        raw_code = (code_el if code_el is not None else el).get_text()
        raw_code = raw_code.replace("\u00a0", " ").replace("\r\n", "\n").replace("\r", "\n").strip("\n")
        if not raw_code.strip():
            return ""
        longest_run = max((len(match.group(0)) for match in BACKTICK_RUN_RE.finditer(raw_code)), default=0)
        fence = "`" * max(3, longest_run + 1)
        return f"\n\n{fence}{lang}\n{raw_code}\n{fence}\n\n"


def slugify(value, max_len=80):
    value = (value or "").lower().strip()
    value = re.sub(r"[^a-z0-9]+", "-", value).strip("-")
    if max_len and len(value) > max_len:
        value = value[:max_len].rstrip("-")
    return value or "article"


def _get_with_retry(session, url, timeout=30, max_retries=3):
    last_exc = None
    for attempt in range(max_retries + 1):
        try:
            response = session.get(url, timeout=timeout)
            status_code = response.status_code
            default_delay = float(2 ** attempt)
            if status_code == 429 and attempt < max_retries:
                delay = _parse_retry_after(response.headers.get("Retry-After", ""), default_delay)
                logging.warning("HTTP 429 for %s; retrying in %.1fs", url, delay)
                time.sleep(delay)
                continue
            if (status_code in RETRYABLE_STATUS_CODES or 500 <= status_code < 600) and attempt < max_retries:
                logging.warning("HTTP %s for %s; retrying in %.1fs", status_code, url, default_delay)
                time.sleep(default_delay)
                continue
            return response
        except requests.RequestException as exc:
            last_exc = exc
            if attempt < max_retries:
                delay = float(2 ** attempt)
                logging.warning("Request error for %s (%s); retrying in %.1fs", url, exc, delay)
                time.sleep(delay)
                continue
            raise
    raise last_exc or requests.RequestException(f"Failed to fetch {url}")


def _remove_clutter(soup):
    for selector in CLUTTER_SELECTORS:
        for node in soup.select(selector):
            node.decompose()

    # Remove ad containers matched by whole token (avoiding words like "upload-" or "download-").
    for node in list(soup.find_all(True)):
        if node.attrs is None:
            continue
        raw_classes = node.get("class") or []
        classes = " ".join(raw_classes) if isinstance(raw_classes, list) else str(raw_classes)
        node_id = node.get("id") or ""
        if (classes and AD_TOKEN_RE.search(classes)) or (node_id and AD_TOKEN_RE.search(node_id)):
            node.decompose()

    for img in list(soup.find_all("img")):
        src = (img.get("src") or "").strip()
        if not src:
            data_src = (img.get("data-src") or "").strip()
            if data_src and not data_src.lower().startswith("data:image/"):
                img["src"] = data_src
                src = data_src
        if not src or src.lower().startswith("data:image/"):
            img.decompose()

    for anchor in list(soup.find_all("a")):
        href = (anchor.get("href") or "").strip().lower()
        if href.startswith("javascript:"):
            anchor.unwrap()

    for pre in soup.find_all("pre"):
        for br in pre.find_all("br"):
            br.replace_with("\n")


def clean_html_to_markdown(html, is_fragment=False):
    soup = BeautifulSoup(html or "", "html.parser")
    if is_fragment:
        target = soup
        _remove_clutter(target)
    else:
        _remove_clutter(soup)
        target = (
            soup.select_one("article")
            or soup.select_one(".article-body")
            or soup.select_one(".article-content")
            or soup.select_one("main")
            or soup.body
            or soup
        )

    converter = _CodeAwareMarkdownConverter(heading_style="ATX", bullets="-")
    markdown = converter.convert_soup(target)
    markdown = markdown.replace("\u00a0", " ").replace("\r\n", "\n").replace("\r", "\n")
    markdown = "\n".join(line.rstrip() for line in markdown.splitlines())
    markdown = re.sub(r"\n{3,}", "\n\n", markdown).strip()
    return markdown


def _make_unique_slug(title, article_id="", article_url=""):
    base = slugify(title)
    if article_id:
        return f"{base}-{article_id}"
    match = ARTICLE_ID_RE.search(article_url or "")
    if match:
        return f"{base}-{match.group(1)}"
    suffix = hashlib.sha256((article_url or title).encode("utf-8")).hexdigest()[:8]
    return f"{base}-{suffix}"


def fetch_from_zendesk(session=None, stats=None):
    global _LAST_SCRAPE_STATS
    session = session or requests.Session()
    if hasattr(session, "headers"):
        session.headers.update(HEADERS)

    run_stats = _prepare_stats(stats, source="zendesk")
    max_articles = int(os.getenv("MAX_ARTICLES", "1000"))
    url = API_URL_EN
    tried_default = False
    articles = []
    seen_ids = set()
    seen_urls = set()
    seen_slugs = set()
    visited_pages = set()
    page_count = 0

    while url and len(articles) < max_articles:
        norm_page_url = _normalize_url(url)
        if norm_page_url in visited_pages:
            logging.warning("Pagination loop detected for %s; stopping", url)
            break
        visited_pages.add(norm_page_url)

        response = _get_with_retry(session, url, timeout=30)
        if response.status_code == 404 and not tried_default and url == API_URL_EN:
            logging.info("Locale endpoint returned 404; retrying %s", API_URL_DEFAULT)
            tried_default = True
            url = API_URL_DEFAULT
            continue
        response.raise_for_status()
        payload = response.json()

        page_count += 1
        run_stats["pages_fetched"] = page_count
        page_articles = payload.get("articles", [])
        logging.info("Fetched Zendesk page %d (%d items): %s", page_count, len(page_articles), url)

        for item in page_articles:
            if len(articles) >= max_articles:
                break
            run_stats["total_seen"] += 1
            if not isinstance(item, dict):
                run_stats["failed"] += 1
                logging.warning("Skipping malformed article item on page %d: %r", page_count, item)
                continue
            if item.get("draft"):
                run_stats["skipped"] += 1
                run_stats["skipped_drafts"] += 1
                continue

            article_id = str(item.get("id") or "").strip()
            title = (item.get("title") or "Untitled article").strip()
            article_url = (item.get("html_url") or urljoin(BASE_URL, item.get("url", ""))).strip()
            norm_url = _normalize_url(article_url)
            slug = _make_unique_slug(title, article_id=article_id, article_url=article_url)

            if (
                (article_id and article_id in seen_ids)
                or (norm_url and norm_url in seen_urls)
                or (slug in seen_slugs)
            ):
                run_stats["skipped"] += 1
                run_stats["skipped_duplicates"] += 1
                logging.debug("Skipping duplicate article: id=%s url=%s", article_id, article_url)
                continue

            body = item.get("body") or ""
            try:
                markdown = clean_html_to_markdown(body, is_fragment=True)
            except Exception as exc:
                run_stats["failed"] += 1
                logging.warning("Failed to convert article %s (%s): %s", article_id or article_url, title, exc)
                continue

            if not markdown:
                run_stats["skipped"] += 1
                run_stats["skipped_empty"] += 1
                continue

            if article_id:
                seen_ids.add(article_id)
            if norm_url:
                seen_urls.add(norm_url)
            seen_slugs.add(slug)

            articles.append({
                "id": article_id,
                "article_id": article_id,
                "title": title,
                "url": article_url,
                "source_url": article_url,
                "updated_at": item.get("updated_at") or "",
                "slug": slug,
                "markdown": markdown,
            })
            run_stats["succeeded"] += 1

        url = payload.get("next_page")
        if page_count >= 100:
            logging.warning("Reached max page safety limit (100); stopping pagination")
            break

    _LAST_SCRAPE_STATS = dict(run_stats)
    logging.info(
        "Zendesk scrape complete | pages=%d succeeded=%d failed=%d skipped=%d (drafts=%d duplicates=%d empty=%d)",
        run_stats["pages_fetched"],
        run_stats["succeeded"],
        run_stats["failed"],
        run_stats["skipped"],
        run_stats["skipped_drafts"],
        run_stats["skipped_duplicates"],
        run_stats["skipped_empty"],
    )
    return articles


def _collect_sitemap_article_urls(session, sitemap_url, visited, collected):
    if sitemap_url in visited:
        return
    visited.add(sitemap_url)
    try:
        response = _get_with_retry(session, sitemap_url, timeout=20)
        if not response.ok:
            return
    except requests.RequestException:
        logging.exception("Could not read sitemap %s", sitemap_url)
        return

    soup = BeautifulSoup(response.text, "xml")
    sitemap_nodes = soup.find_all("sitemap")
    if sitemap_nodes:
        for node in sitemap_nodes:
            loc = node.find("loc")
            if loc:
                child_url = loc.get_text(strip=True)
                if child_url:
                    _collect_sitemap_article_urls(session, child_url, visited, collected)
        return

    for url_node in soup.find_all("url"):
        loc = url_node.find("loc")
        if not loc:
            continue
        value = loc.get_text(strip=True)
        if "/articles/" in value and value not in collected:
            collected.append(value)


def _extract_updated_at(soup):
    meta = soup.find("meta", attrs={"property": "article:modified_time"})
    if meta and meta.get("content"):
        return meta["content"].strip()
    time_node = soup.find("time")
    if time_node and time_node.get("datetime"):
        return time_node["datetime"].strip()
    return ""


def fetch_from_sitemap(session=None, stats=None):
    global _LAST_SCRAPE_STATS
    session = session or requests.Session()
    if hasattr(session, "headers"):
        session.headers.update(HEADERS)

    run_stats = _prepare_stats(stats, source="sitemap")
    max_articles = int(os.getenv("MAX_ARTICLES", "1000"))
    sitemap_candidates = [
        BASE_URL + "/sitemap.xml",
        BASE_URL + "/hc/sitemap.xml",
    ]
    visited_sitemaps = set()
    article_urls = []
    for sitemap_url in sitemap_candidates:
        _collect_sitemap_article_urls(session, sitemap_url, visited_sitemaps, article_urls)
        if article_urls:
            break

    articles = []
    seen_ids = set()
    seen_urls = set()
    seen_slugs = set()
    for article_url in article_urls:
        if len(articles) >= max_articles:
            break
        run_stats["total_seen"] += 1
        norm_url = _normalize_url(article_url)
        if norm_url in seen_urls:
            run_stats["skipped"] += 1
            run_stats["skipped_duplicates"] += 1
            continue

        try:
            response = _get_with_retry(session, article_url, timeout=25)
            response.raise_for_status()
            soup = BeautifulSoup(response.text, "html.parser")
            title_node = soup.select_one("h1")
            title = title_node.get_text(" ", strip=True) if title_node else "Untitled article"
            body_node = (
                soup.select_one("article")
                or soup.select_one(".article-body")
                or soup.select_one(".article-content")
                or soup.select_one("main")
            )
            if not body_node:
                run_stats["skipped"] += 1
                run_stats["skipped_empty"] += 1
                continue
            markdown = clean_html_to_markdown(str(body_node), is_fragment=False)
            if not markdown:
                run_stats["skipped"] += 1
                run_stats["skipped_empty"] += 1
                continue
            match = ARTICLE_ID_RE.search(article_url)
            article_id = match.group(1) if match else ""
            slug = _make_unique_slug(title, article_id=article_id, article_url=article_url)
            if (article_id and article_id in seen_ids) or (slug in seen_slugs):
                run_stats["skipped"] += 1
                run_stats["skipped_duplicates"] += 1
                continue

            if article_id:
                seen_ids.add(article_id)
            seen_urls.add(norm_url)
            seen_slugs.add(slug)

            articles.append({
                "id": article_id,
                "article_id": article_id,
                "title": title,
                "url": article_url,
                "source_url": article_url,
                "updated_at": _extract_updated_at(soup),
                "slug": slug,
                "markdown": markdown,
            })
            run_stats["succeeded"] += 1
            time.sleep(0.15)
        except Exception as exc:
            run_stats["failed"] += 1
            logging.warning("Failed to fetch article %s: %s", article_url, exc)

    _LAST_SCRAPE_STATS = dict(run_stats)
    logging.info(
        "Sitemap scrape complete | succeeded=%d failed=%d skipped=%d (duplicates=%d empty=%d)",
        run_stats["succeeded"],
        run_stats["failed"],
        run_stats["skipped"],
        run_stats["skipped_duplicates"],
        run_stats["skipped_empty"],
    )
    return articles


def scrape_articles():
    global _LAST_SCRAPE_STATS
    logging.info("Starting scrape from %s", BASE_URL)
    _LAST_SCRAPE_STATS = new_scrape_stats(source="zendesk")
    try:
        articles = fetch_from_zendesk()
        if articles:
            if _LAST_SCRAPE_STATS["succeeded"] == 0:
                _LAST_SCRAPE_STATS["succeeded"] = len(articles)
            logging.info("Zendesk API returned %d articles", len(articles))
            return articles
        logging.warning("Zendesk API returned no articles; trying sitemap fallback")
    except (requests.RequestException, ValueError) as exc:
        logging.warning("Zendesk API unavailable (%s); trying sitemap fallback", exc)

    _LAST_SCRAPE_STATS = new_scrape_stats(source="sitemap")
    articles = fetch_from_sitemap()
    if articles and _LAST_SCRAPE_STATS["succeeded"] == 0:
        _LAST_SCRAPE_STATS["succeeded"] = len(articles)
    logging.info("Sitemap fallback returned %d articles", len(articles))
    return articles
