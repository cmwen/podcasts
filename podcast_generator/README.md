# Podcast generator

This module converts posts from the `cmwen.github.io` blog into podcast audio
using the Kokoro TTS engine. The blog checkout is an input; transcripts and
published output are owned by this repository.

Key features
- Automatic model download and language-aware synthesis (English and Traditional Chinese)
- Automatic chunking for long posts
- RSS feed generation for multi-language podcast feeds
- Optional LLM-provided transcripts to drive TTS output for better listening quality

Usage
1. Clone `podcasts` next to `cmwen.github.io`, then install the Python dependencies:

```bash
uv sync
```

2. Generate a podcast for a post:

```bash
uv run podcast-generate --posts "my-post-slug"
```

3. CLI options
- `--posts`: comma separated slug(s)
- `--all`: generate for all posts
- `--force`: regenerate audio even if it exists
- `--refresh-feeds`: rebuild feeds from existing audio without synthesizing
- `--content-dir`: blog Markdown directory (defaults to the sibling checkout)
- `--transcripts-dir`: transcript directory (defaults to `transcripts`)
- `--output-dir`: output directory (defaults to `public`)
- `--site-url`: canonical site origin used in generated feed URLs

LLM transcripts
----------------

To provide a human-optimized transcript produced by an LLM (recommended for long/technical posts), save one of the following files in the transcripts folder:

- `transcripts/<slug>.txt` — a generic transcript file used for posts in any language
- `transcripts/<slug>.<lang>.txt` — language-specific transcript (for example, `my-post.zh-hant.txt`)

The generator will prioritize language-specific transcripts, then fall back to the generic one. When a transcript exists the TTS engine will use it as the audio input instead of converting the markdown to speech; this is useful to remove code, tables, and other anti-audio constructs.

Agent & LLM workflow
---------------------

Use the `podcast-generator` agent (see `.github/agents/podcast-generator.agent.md`) to instruct a chat LLM to produce a transcript optimized for audio. Once the transcript file is saved to the `transcripts/` folder, running the generator for the post will synthesize audio from the transcript and publish the episode.

Best practices
- Keep transcripts concise and spoken-style — LLMs can convert code into a short, plain-language explanation.
- Verify the transcript by reading it out loud before generating audio.
- Use language suffixes for transcripts when generating audio in other languages.

Troubleshooting
- If no transcripts are found, the system automatically derives TTS-friendly text from the markdown body.
- If the audio file already exists and you change the transcript, re-run with `--force` to update the audio.
