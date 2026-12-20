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
    ".breadcrumbs",
    ".share",
    ".social-links",
    ".related-articles",
    "[role=navigation]",
    "[role=banner]",
    "[role=contentinfo]",
    ".cookie-banner",
    ".advertisement",
    ".promo-banner",
]

AD_TOKEN_RE = re.compile(r"(^|[-_\s])ad([-_\s]|$)|advert", re.IGNORECASE)
LANG_CLASS_RE = re.compile(r"(?:language|lang)-([a-zA-Z0-9_+-]+)")
ARTICLE_ID_RE = re.compile(r"/articles/(\d+)")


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
        raw_code = raw_code.replace("\r\n", "\n").replace("\r", "\n").strip("\n")
        if not raw_code.strip():
            return ""
        return f"\n\n```{lang}\n{raw_code}\n```\n\n"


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
            if response.status_code == 429 and attempt < max_retries:
                retry_after = response.headers.get("Retry-After", "").strip()
                delay = float(retry_after) if retry_after.isdigit() else float(2 ** attempt)
                logging.warning("HTTP 429 for %s; retrying in %.1fs", url, delay)
                time.sleep(delay)
                continue
            if 500 <= response.status_code < 600 and attempt < max_retries:
                delay = float(2 ** attempt)
                logging.warning("HTTP %s for %s; retrying in %.1fs", response.status_code, url, delay)
                time.sleep(delay)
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
        classes = " ".join(node.get("class") or [])
        node_id = node.get("id") or ""
        if (classes and AD_TOKEN_RE.search(classes)) or (node_id and AD_TOKEN_RE.search(node_id)):
            node.decompose()

    for img in list(soup.find_all("img")):
        src = (img.get("src") or "").strip().lower()
        if src.startswith("data:image/"):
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
    markdown = markdown.replace("\r\n", "\n").replace("\r", "\n")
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


def fetch_from_zendesk(session=None):
    session = session or requests.Session()
    if hasattr(session, "headers"):
        session.headers.update(HEADERS)

    max_articles = int(os.getenv("MAX_ARTICLES", "1000"))
    url = API_URL_EN
    tried_default = False
    articles = []
    seen_keys = set()
    page_count = 0

    while url and len(articles) < max_articles:
        response = _get_with_retry(session, url, timeout=30)
        if response.status_code == 404 and not tried_default and url == API_URL_EN:
            logging.info("Locale endpoint returned 404; retrying %s", API_URL_DEFAULT)
            tried_default = True
            url = API_URL_DEFAULT
            continue
        response.raise_for_status()
        payload = response.json()

        for item in payload.get("articles", []):
            if item.get("draft"):
                continue
            article_id = str(item.get("id") or "").strip()
            title = (item.get("title") or "Untitled article").strip()
            article_url = item.get("html_url") or urljoin(BASE_URL, item.get("url", ""))
            dedupe_key = article_id or article_url
            if dedupe_key in seen_keys:
                continue

            body = item.get("body") or ""
            markdown = clean_html_to_markdown(body, is_fragment=True)
            if not markdown:
                continue

            seen_keys.add(dedupe_key)
            articles.append({
                "id": article_id,
                "title": title,
                "url": article_url,
                "updated_at": item.get("updated_at") or "",
                "slug": _make_unique_slug(title, article_id=article_id, article_url=article_url),
                "markdown": markdown,
            })
            if len(articles) >= max_articles:
                break

        page_count += 1
        url = payload.get("next_page")
        if page_count >= 100:
            break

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


def fetch_from_sitemap(session=None):
    session = session or requests.Session()
    if hasattr(session, "headers"):
        session.headers.update(HEADERS)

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
    seen = set()
    for article_url in article_urls:
        if article_url in seen:
            continue
        seen.add(article_url)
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
                continue
            markdown = clean_html_to_markdown(str(body_node), is_fragment=False)
            if not markdown:
                continue
            match = ARTICLE_ID_RE.search(article_url)
            article_id = match.group(1) if match else ""
            articles.append({
                "id": article_id,
                "title": title,
                "url": article_url,
                "updated_at": _extract_updated_at(soup),
                "slug": _make_unique_slug(title, article_id=article_id, article_url=article_url),
                "markdown": markdown,
            })
            if len(articles) >= max_articles:
                break
            time.sleep(0.15)
        except requests.RequestException:
            logging.warning("Failed to fetch article: %s", article_url)

    return articles


def scrape_articles():
    logging.info("Starting scrape from %s", BASE_URL)
    try:
        articles = fetch_from_zendesk()
        if articles:
            logging.info("Zendesk API returned %d articles", len(articles))
            return articles
        logging.warning("Zendesk API returned no articles; trying sitemap fallback")
    except (requests.RequestException, ValueError) as exc:
        logging.warning("Zendesk API unavailable (%s); trying sitemap fallback", exc)

    articles = fetch_from_sitemap()
    logging.info("Sitemap fallback returned %d articles", len(articles))
    return articles
