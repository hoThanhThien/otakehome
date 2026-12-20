from unittest.mock import MagicMock, patch

import requests

import scraper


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
