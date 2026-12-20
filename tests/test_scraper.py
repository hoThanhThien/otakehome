import json
from unittest.mock import MagicMock, patch

import pytest
import requests

import scraper
import syncer


def _mock_response(status_code=200, json_data=None, text="", headers=None):
    resp = MagicMock()
    resp.status_code = status_code
    resp.ok = 200 <= status_code < 400
    resp.text = text
    resp.headers = headers or {}
    if json_data is not None:
        resp.json.return_value = json_data
    if status_code >= 400:
        resp.raise_for_status.side_effect = requests.HTTPError(f"HTTP {status_code}")
    else:
        resp.raise_for_status.return_value = None
    return resp


def test_slugify_normalizes_and_truncates():
    assert scraper.slugify("How do I add a YouTube video?") == "how-do-i-add-a-youtube-video"
    long_title = "Very Long Article Title " * 10
    slug = scraper.slugify(long_title, max_len=40)
    assert len(slug) <= 40
    assert not slug.endswith("-")
    assert scraper.slugify("!!!") == "article"


def test_clean_html_preserves_headings_relative_links_and_code_blocks():
    html = """
    <html>
      <body>
        <nav>Site Nav</nav>
        <header>Header Banner</header>
        <article>
          <h2>Setup Guide</h2>
          <p>See <a href="/hc/en-us/articles/123">related article</a> or <a href="#step-2">Step 2</a>.</p>
          <p>Ignore <a href="javascript:void(0)">click here</a>.</p>
          <div class="download-box">Keep legitimate download container</div>
          <div class="ad-banner">Buy now!</div>
          <img src="data:image/png;base64,AAAA" alt="pixel" />
          <script>alert("x")</script>
          <style>.x { color: red; }</style>
          <pre><code class="language-python">print("a")<br/>print("b")</code></pre>
        </article>
        <footer>Footer Links</footer>
      </body>
    </html>
    """
    md = scraper.clean_html_to_markdown(html, is_fragment=False)
    assert "## Setup Guide" in md
    assert "[related article](/hc/en-us/articles/123)" in md
    assert "[Step 2](#step-2)" in md
    assert "javascript:" not in md
    assert "click here" in md
    assert "Keep legitimate download container" in md
    assert "Buy now!" not in md
    assert "Site Nav" not in md
    assert "Header Banner" not in md
    assert "Footer Links" not in md
    assert "data:image/" not in md
    assert "alert(" not in md
    assert "```python\nprint(\"a\")\nprint(\"b\")\n```" in md


def test_clean_html_fragment_keeps_siblings_when_nested_article_exists():
    fragment = """
    <p>Intro paragraph before nested box.</p>
    <article><p>Inside nested article element.</p></article>
    <p>Outro paragraph after nested box.</p>
    """
    md = scraper.clean_html_to_markdown(fragment, is_fragment=True)
    assert "Intro paragraph before nested box." in md
    assert "Inside nested article element." in md
    assert "Outro paragraph after nested box." in md


def test_fetch_from_zendesk_paginates_skips_drafts_and_retries_429():
    session = MagicMock()
    page1_429 = _mock_response(status_code=429, headers={"Retry-After": "0"})
    page1_ok = _mock_response(
        status_code=200,
        json_data={
            "articles": [
                {
                    "id": 101,
                    "title": "Add YouTube Video",
                    "html_url": "https://support.optisigns.com/hc/en-us/articles/101",
                    "updated_at": "2026-01-01T00:00:00Z",
                    "draft": False,
                    "body": "<h2>Steps</h2><p>Paste the YouTube URL.</p>",
                },
                {
                    "id": 102,
                    "title": "Draft Article",
                    "html_url": "https://support.optisigns.com/hc/en-us/articles/102",
                    "draft": True,
                    "body": "<p>Hidden</p>",
                },
            ],
            "next_page": "https://support.optisigns.com/api/v2/help_center/en-us/articles.json?page=2",
        },
    )
    page2_ok = _mock_response(
        status_code=200,
        json_data={
            "articles": [
                {
                    "id": 103,
                    "title": "Weather App",
                    "html_url": "https://support.optisigns.com/hc/en-us/articles/103",
                    "updated_at": "2026-01-02T00:00:00Z",
                    "draft": False,
                    "body": "<p>Configure your location.</p>",
                }
            ],
            "next_page": None,
        },
    )
    session.get.side_effect = [page1_429, page1_ok, page2_ok]

    with patch("scraper.time.sleep") as mock_sleep:
        articles = scraper.fetch_from_zendesk(session=session)

    mock_sleep.assert_called()
    assert len(articles) == 2
    assert articles[0]["slug"] == "add-youtube-video-101"
    assert articles[1]["slug"] == "weather-app-103"


def test_fetch_from_sitemap_recurses_sitemapindex():
    session = MagicMock()
    index_xml = """
    <sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
      <sitemap><loc>https://support.optisigns.com/sitemap-articles.xml</loc></sitemap>
    </sitemapindex>
    """
    child_xml = """
    <urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
      <url><loc>https://support.optisigns.com/hc/en-us/articles/555-guide</loc></url>
    </urlset>
    """
    article_html = """
    <html>
      <head><meta property="article:modified_time" content="2026-02-01T12:00:00Z" /></head>
      <body>
        <h1>Guide Title</h1>
        <article><p>Article content from sitemap.</p></article>
      </body>
    </html>
    """
    responses = {
        "https://support.optisigns.com/sitemap.xml": _mock_response(text=index_xml),
        "https://support.optisigns.com/sitemap-articles.xml": _mock_response(text=child_xml),
        "https://support.optisigns.com/hc/en-us/articles/555-guide": _mock_response(text=article_html),
    }
    session.get.side_effect = lambda url, timeout=20: responses[url]

    with patch("scraper.time.sleep"):
        articles = scraper.fetch_from_sitemap(session=session)

    assert len(articles) == 1
    assert articles[0]["id"] == "555"
    assert articles[0]["slug"] == "guide-title-555"
    assert articles[0]["updated_at"] == "2026-02-01T12:00:00Z"
    assert "Article content from sitemap." in articles[0]["markdown"]


def test_scrape_articles_falls_back_to_sitemap_on_api_error():
    expected = [{"id": "1", "title": "Fallback", "url": "https://example.com/1", "slug": "fallback-1", "markdown": "ok"}]
    with patch("scraper.fetch_from_zendesk", side_effect=requests.RequestException("boom")), \
         patch("scraper.fetch_from_sitemap", return_value=expected) as mock_sitemap:
        result = scraper.scrape_articles()

    mock_sitemap.assert_called_once()
    assert result == expected
    assert scraper.get_last_scrape_stats()["succeeded"] == 1


def test_clean_html_removes_all_clutter_and_keeps_legitimate_ad_substrings():
    html = """
    <html>
      <body>
        <nav>Top Nav</nav>
        <header class="site-header">Site Header</header>
        <div role="search">Search Box</div>
        <div role="navigation">Aria Nav</div>
        <aside>Aside Content</aside>
        <div class="sidebar">Sidebar Class</div>
        <div id="sidebar">Sidebar ID</div>
        <div role="complementary">Complementary</div>
        <div class="breadcrumbs">Home > Docs</div>
        <div class="share">Share this</div>
        <div class="social-links">Twitter</div>
        <div class="related-articles">Related</div>
        <div class="advertisement">Big Ad</div>
        <div class="promo-banner">Promo</div>
        <div class="ads">Ads List</div>
        <div class="ad-container">Ad Container</div>
        <div class="sponsored">Sponsored</div>
        <div class="article-comments">Comments</div>
        <div class="article-subscribe">Subscribe</div>
        <article>
          <h2>Main Content</h2>
          <div class="download-box">Keep download box</div>
          <div class="upload-panel">Keep upload panel</div>
          <div class="lead-note">Keep lead note</div>
          <img src="" alt="empty" />
          <img src="data:image/gif;base64,R0lGODlh" alt="tracker" />
          <a href="javascript:void(0)">Keep label</a>
          <script>console.log("bad")</script>
          <style>.bad{}</style>
          <noscript>No JS</noscript>
          <iframe src="https://ads.example.com"></iframe>
          <svg><path d="M0 0"/></svg>
          <form><input name="q"/></form>
          <button>Click</button>
        </article>
        <footer class="site-footer">Site Footer</footer>
      </body>
    </html>
    """
    md = scraper.clean_html_to_markdown(html, is_fragment=False)
    for unwanted in [
        "Top Nav",
        "Site Header",
        "Search Box",
        "Aria Nav",
        "Aside Content",
        "Sidebar Class",
        "Sidebar ID",
        "Complementary",
        "Home > Docs",
        "Share this",
        "Twitter",
        "Related",
        "Big Ad",
        "Promo",
        "Ads List",
        "Ad Container",
        "Sponsored",
        "Comments",
        "Subscribe",
        "console.log",
        ".bad",
        "No JS",
        "Site Footer",
        "data:image/",
        "javascript:",
    ]:
        assert unwanted not in md

    assert "## Main Content" in md
    assert "Keep download box" in md
    assert "Keep upload panel" in md
    assert "Keep lead note" in md
    assert "Keep label" in md
    assert "![empty]" not in md


def test_clean_html_converts_markdown_elements_and_normalizes_whitespace():
    html = """
    <h1>Main\u00a0Heading</h1>
    <h2>Sub Heading</h2>
    <h3>Minor Heading</h3>
    <p>Run <code>pip install -r requirements.txt</code> and read
       <a href="/hc/en-us/articles/42">internal doc</a>,
       <a href="#details">details</a>, and
       <a href="../overview">overview</a>.</p>
    <ul>
      <li>Bullet one</li>
      <li>Bullet two<ul><li>Nested bullet</li></ul></li>
    </ul>
    <ol>
      <li>First step</li>
      <li>Second step</li>
    </ol>
    <p><img src="/hc/article_attachments/123.png" alt="Relative image" /></p>
    <p><img data-src="https://support.optisigns.com/img/lazy.png" alt="Lazy image" /></p>
    <pre><code class="lang-markdown">Example fence:<br/>```python<br/>print("hi\u00a0there")<br/>```</code></pre>
    <p></p><p></p><p>Final line.</p>
    """
    md = scraper.clean_html_to_markdown(html, is_fragment=True)
    assert "# Main Heading" in md
    assert "## Sub Heading" in md
    assert "### Minor Heading" in md
    assert "`pip install -r requirements.txt`" in md
    assert "[internal doc](/hc/en-us/articles/42)" in md
    assert "[details](#details)" in md
    assert "[overview](../overview)" in md
    assert "- Bullet one" in md
    assert "- Bullet two" in md
    assert "- Nested bullet" in md
    assert "1. First step" in md
    assert "2. Second step" in md
    assert "![Relative image](/hc/article_attachments/123.png)" in md
    assert "![Lazy image](https://support.optisigns.com/img/lazy.png)" in md
    assert "````markdown\nExample fence:\n```python\nprint(\"hi there\")\n```\n````" in md
    assert "\u00a0" not in md
    assert "\n\n\n" not in md
    assert md.endswith("Final line.")


def test_fetch_from_zendesk_multipage_loop_guard_and_max_articles(monkeypatch):
    page1_url = scraper.API_URL_EN
    page2_url = scraper.BASE_URL + "/api/v2/help_center/en-us/articles.json?page=2"
    page3_url = scraper.BASE_URL + "/api/v2/help_center/en-us/articles.json?page=3"

    def _article(idx):
        return {
            "id": idx,
            "title": f"Article {idx}",
            "html_url": f"https://support.optisigns.com/hc/en-us/articles/{idx}",
            "updated_at": f"2026-01-0{idx}T00:00:00Z",
            "draft": False,
            "body": f"<p>Body {idx}</p>",
        }

    session = MagicMock()
    session.get.side_effect = [
        _mock_response(json_data={"articles": [_article(1), _article(2)], "next_page": page2_url}),
        _mock_response(json_data={"articles": [_article(3)], "next_page": page3_url}),
        _mock_response(json_data={"articles": [_article(4)], "next_page": page1_url}),
    ]
    monkeypatch.setenv("MAX_ARTICLES", "10")
    stats = {}
    articles = scraper.fetch_from_zendesk(session=session, stats=stats)
    assert [a["article_id"] for a in articles] == ["1", "2", "3", "4"]
    assert stats["pages_fetched"] == 3
    assert stats["succeeded"] == 4
    assert session.get.call_count == 3

    # Verify MAX_ARTICLES stops mid-page.
    session2 = MagicMock()
    session2.get.side_effect = [
        _mock_response(json_data={"articles": [_article(1), _article(2)], "next_page": page2_url}),
    ]
    monkeypatch.setenv("MAX_ARTICLES", "1")
    limited = scraper.fetch_from_zendesk(session=session2)
    assert len(limited) == 1
    assert limited[0]["article_id"] == "1"


def test_get_with_retry_handles_429_408_5xx_request_errors_and_exhaustion():
    session = MagicMock()
    session.get.side_effect = [
        _mock_response(status_code=429, headers={"Retry-After": "0.5"}),
        _mock_response(status_code=429, headers={"Retry-After": "invalid"}),
        _mock_response(status_code=408),
        _mock_response(status_code=503),
        requests.ConnectionError("transient"),
        _mock_response(status_code=200, json_data={"ok": True}),
    ]
    with patch("scraper.time.sleep") as mock_sleep:
        resp = scraper._get_with_retry(session, "https://example.com/api", max_retries=5)

    assert resp.status_code == 200
    assert mock_sleep.call_count == 5
    # First 429 honored numeric float Retry-After=0.5
    assert mock_sleep.call_args_list[0].args == (0.5,)
    # Second 429 fell back to exponential backoff 2**1 = 2.0
    assert mock_sleep.call_args_list[1].args == (2.0,)

    fail_session = MagicMock()
    fail_session.get.side_effect = requests.Timeout("timed out")
    with patch("scraper.time.sleep"), pytest.raises(requests.Timeout):
        scraper._get_with_retry(fail_session, "https://example.com/api", max_retries=2)
    assert fail_session.get.call_count == 3


def test_fetch_from_zendesk_falls_back_to_default_endpoint_on_404():
    session = MagicMock()
    session.get.side_effect = [
        _mock_response(status_code=404),
        _mock_response(
            status_code=200,
            json_data={
                "articles": [
                    {
                        "id": 99,
                        "title": "Default Endpoint Article",
                        "html_url": "https://support.optisigns.com/hc/articles/99",
                        "updated_at": "2026-03-01T00:00:00Z",
                        "draft": False,
                        "body": "<p>Content</p>",
                    }
                ],
                "next_page": None,
            },
        ),
    ]
    articles = scraper.fetch_from_zendesk(session=session)
    assert len(articles) == 1
    assert session.get.call_args_list[0].args[0] == scraper.API_URL_EN
    assert session.get.call_args_list[1].args[0] == scraper.API_URL_DEFAULT


def test_fetch_from_zendesk_deduplicates_and_reports_stats():
    page2_url = scraper.BASE_URL + "/api/v2/help_center/en-us/articles.json?page=2"
    session = MagicMock()
    session.get.side_effect = [
        _mock_response(
            json_data={
                "articles": [
                    {
                        "id": 10,
                        "title": "First Guide",
                        "html_url": "https://support.optisigns.com/hc/en-us/articles/10/",
                        "updated_at": "2026-01-01T00:00:00Z",
                        "draft": False,
                        "body": "<p>Original body</p>",
                    },
                    {
                        "id": 10,  # duplicate by id
                        "title": "First Guide Copy",
                        "html_url": "https://support.optisigns.com/hc/en-us/articles/10-copy",
                        "draft": False,
                        "body": "<p>Duplicate by id</p>",
                    },
                    {
                        "id": 11,  # duplicate by normalized URL (no trailing slash)
                        "title": "Different Title",
                        "html_url": "https://support.optisigns.com/hc/en-us/articles/10",
                        "draft": False,
                        "body": "<p>Duplicate by url</p>",
                    },
                    {
                        "id": 12,
                        "title": "Draft",
                        "html_url": "https://support.optisigns.com/hc/en-us/articles/12",
                        "draft": True,
                        "body": "<p>Hidden</p>",
                    },
                    {
                        "id": 13,
                        "title": "Empty Body",
                        "html_url": "https://support.optisigns.com/hc/en-us/articles/13",
                        "draft": False,
                        "body": "   <script>x</script>  ",
                    },
                    "not-a-dict",  # malformed item -> failed
                ],
                "next_page": page2_url,
            }
        ),
        _mock_response(
            json_data={
                "articles": [
                    {
                        "id": 14,
                        "title": "Conversion Error",
                        "html_url": "https://support.optisigns.com/hc/en-us/articles/14",
                        "draft": False,
                        "body": "<p>Boom</p>",
                    },
                    {
                        "id": "",  # duplicate by slug with First Guide if matching id/url
                        "title": "Second Guide",
                        "html_url": "https://support.optisigns.com/hc/en-us/articles/20",
                        "draft": False,
                        "body": "<p>Second body</p>",
                    },
                    {
                        "id": "",  # same slug second-guide-20
                        "title": "Second Guide",
                        "html_url": "https://support.optisigns.com/hc/en-us/articles/20?ref=dup",
                        "draft": False,
                        "body": "<p>Duplicate by slug</p>",
                    },
                ],
                "next_page": None,
            }
        ),
    ]

    orig_clean = scraper.clean_html_to_markdown

    def _flaky_clean(html, is_fragment=False):
        if "Boom" in (html or ""):
            raise ValueError("conversion exploded")
        return orig_clean(html, is_fragment=is_fragment)

    stats = {}
    with patch("scraper.clean_html_to_markdown", side_effect=_flaky_clean):
        articles = scraper.fetch_from_zendesk(session=session, stats=stats)

    assert len(articles) == 2
    assert articles[0]["source_url"] == "https://support.optisigns.com/hc/en-us/articles/10/"
    assert articles[0]["article_id"] == "10"
    assert stats["succeeded"] == 2
    assert stats["failed"] == 2
    assert stats["skipped"] == 5
    assert stats["skipped_drafts"] == 1
    assert stats["skipped_duplicates"] == 3
    assert stats["skipped_empty"] == 1


def test_write_and_save_scraped_articles_metadata_and_stats(tmp_path):
    article = {
        "article_id": "42",
        "title": 'API Guide: "Auth" & Setup',
        "slug": "api-guide-auth-setup-42",
        "source_url": "https://support.optisigns.com/hc/en-us/articles/42",
        "updated_at": "2026-04-01T10:20:30Z",
        "markdown": "## Overview\n\nUse `token` header.",
    }
    dup_article = dict(article, markdown="Duplicate content")
    empty_article = {"slug": "empty-99", "title": "Empty", "source_url": "https://ex/99", "markdown": "   "}
    bad_article = {"slug": "bad-100", "title": "Bad", "source_url": "https://ex/100", "markdown": "Valid"}

    orig_write = syncer.write_article

    def _flaky_write(entry, articles_dir):
        if entry["slug"] == "bad-100":
            raise OSError("disk full")
        return orig_write(entry, articles_dir)

    with patch("syncer.write_article", side_effect=_flaky_write):
        saved = syncer.save_scraped_articles(
            [article, dup_article, empty_article, bad_article],
            data_dir=tmp_path,
        )

    assert saved == 1
    assert syncer.get_last_save_stats() == {"succeeded": 1, "failed": 1, "skipped": 2}

    md_path = tmp_path / "articles" / "api-guide-auth-setup-42.md"
    assert md_path.exists()
    content = md_path.read_text(encoding="utf-8")
    assert content.startswith("---\n")
    frontmatter_block = content.split("---\n", 2)[1]
    meta = {}
    for line in frontmatter_block.strip().splitlines():
        key, raw_val = line.split(": ", 1)
        meta[key] = json.loads(raw_val)

    assert meta == {
        "title": 'API Guide: "Auth" & Setup',
        "slug": "api-guide-auth-setup-42",
        "article_id": "42",
        "source_url": "https://support.optisigns.com/hc/en-us/articles/42",
        "updated_at": "2026-04-01T10:20:30Z",
    }
    assert "## Overview" in content
    assert "`token`" in content
