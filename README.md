# cmwen podcasts

Podcast audio, RSS feeds, transcripts, and the Kokoro TTS generator for
[cmwen.github.io](https://cmwen.github.io/).

The repository is published with GitHub Pages at
`https://cmwen.github.io/podcasts/`. Keeping the project repository name as
`podcasts` preserves the episode and feed URLs that were previously served by
the main site repository.

## Published feeds

- All episodes: https://cmwen.github.io/podcasts/feed.xml
- English: https://cmwen.github.io/podcasts/en/feed.xml
- Traditional Chinese: https://cmwen.github.io/podcasts/zh-hant/feed.xml

## Local setup

Clone this repository next to the blog repository so the default content path
works without configuration:

```text
parent/
├── cmwen.github.io/
└── podcasts/
```

Then install dependencies and inspect the generator:

```bash
uv sync
uv run podcast-generate --help
uv run podcast-generate --all --dry-run
```

Use `--content-dir` or `BLOG_CONTENT_DIR` when the blog lives elsewhere:

```bash
uv run podcast-generate \
  --content-dir /path/to/cmwen.github.io/src/content/blog \
  --posts "post-slug"
```

Curated transcripts live in `transcripts/`. Generated MP3s and RSS feeds go
to `public/`, which is deployed directly by the Pages workflow.

See [podcast_generator/README.md](podcast_generator/README.md) for the detailed
generation workflow.

