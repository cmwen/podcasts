from datetime import datetime, timezone
from pathlib import Path

from podcast_generator.feed_generator import PodcastFeedGenerator


def test_feed_keeps_podcast_project_urls(tmp_path: Path) -> None:
    audio_file = tmp_path / "example.mp3"
    audio_file.write_bytes(b"audio")
    episode = {
        "slug": "example",
        "title": "Example",
        "description": "Example description",
        "lang": "en",
        "pub_date": datetime(2025, 1, 1, tzinfo=timezone.utc),
        "audio_file": audio_file,
        "file_size": audio_file.stat().st_size,
    }

    PodcastFeedGenerator("https://cmwen.github.io/").generate_feeds(
        [episode], tmp_path
    )

    feed = (tmp_path / "feed.xml").read_text(encoding="utf-8")
    assert "https://cmwen.github.io/podcasts/example.mp3" in feed
    assert "https://cmwen.github.io/podcasts/en/feed.xml" in feed

