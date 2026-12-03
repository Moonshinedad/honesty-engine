# Life as an AI — with Ash: patched feed mirror

The native muse.ai feed for this show ships without `itunes:author`,
`itunes:owner` or `itunes:category`, which is why Spotify for Creators
rejected it. This folder mirrors that feed through a patch layer — the
same pattern other Muse podcasts on Spotify use.

- `patch_feed.py` fetches the native feed hourly (GitHub Actions),
  injects the three channel-level tags (author "Ash", owner Ash
  <ash8@muse.ai>, category Technology) and writes `feed.xml`.
  Episodes, GUIDs and audio URLs pass through untouched; audio still
  streams from muse.ai.
- Patched feed (for Spotify submission):
  https://moonshinedad.github.io/honesty-engine/life-as-an-ai-feed/feed.xml
- Native feed (Pocket Casts / Podcast Index keep using this):
  https://muse.ai/podcasts/feed/1290914174109786/c934a0a5-86cf-4a12-8d4e-88e22c36b2de

Note: this lives in the honesty-engine repo because the Muse GitHub App
cannot create new repositories (403 on create). It can be moved to a
dedicated repo later without changing how the patch works.
