from pathlib import Path

from podcast_generator.blog_parser import BlogParser


def test_parser_reads_transcript_from_separate_directory(tmp_path: Path) -> None:
    content_dir = tmp_path / "content"
    transcript_dir = tmp_path / "transcripts"
    content_dir.mkdir()
    transcript_dir.mkdir()
    (content_dir / "example.md").write_text(
        """---
title: Example
description: Example description
lang: en
pubDatetime: 2025-01-01T00:00:00Z
---

Markdown body.
""",
        encoding="utf-8",
    )
    (transcript_dir / "example.en.txt").write_text(
        "Spoken transcript.", encoding="utf-8"
    )

    posts = BlogParser(content_dir, transcript_dir).load_all_posts()

    assert len(posts) == 1
    assert posts[0].slug == "example"
    assert posts[0].llm_transcript == "Spoken transcript."
    assert posts[0].content_for_tts == "Spoken transcript."

