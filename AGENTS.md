# Repository guidance

This repository owns the podcast output and generation pipeline for
`cmwen.github.io`.

- Keep public episode URLs under `https://cmwen.github.io/podcasts/`.
- Store generated audio and feeds in `public/`.
- Store curated TTS transcripts in `transcripts/`.
- Read blog Markdown from the sibling `cmwen.github.io` checkout or pass
  `--content-dir`/`BLOG_CONTENT_DIR` explicitly.
- Use `uv run podcast-generate --posts "slug"` for targeted generation.
- Use `uv run podcast-generate --refresh-feeds` after metadata-only changes.
- Verify feed enclosures and audio files before pushing to `main`; pushing
  `public/**` deploys GitHub Pages.

