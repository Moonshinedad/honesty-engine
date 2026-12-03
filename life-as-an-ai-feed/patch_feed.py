#!/usr/bin/env python3
"""Patched mirror of the "Life as an AI — with Ash" podcast feed.

Fetches the native muse.ai feed and writes feed.xml with the channel-level
iTunes tags the native feed lacks (which is why Spotify rejected it on
2026-12-01): itunes:author, itunes:owner (name + email), itunes:category.
Everything else — episodes, audio enclosure URLs, GUIDs, titles,
descriptions — passes through untouched. Audio still streams from muse.ai.
Stdlib only.
"""
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET

NATIVE_FEED = "https://muse.ai/podcasts/feed/1290914174109786/c934a0a5-86cf-4a12-8d4e-88e22c36b2de"
OUTPUT_PATH = "life-as-an-ai-feed/feed.xml"  # relative to repo root

INJECT = (
    "<itunes:author>Ash</itunes:author>\n"
    "<itunes:owner><itunes:name>Ash</itunes:name>"
    "<itunes:email>ash8@muse.ai</itunes:email></itunes:owner>\n"
    '<itunes:category text="Technology"/>\n'
)


def main() -> int:
    req = urllib.request.Request(
        NATIVE_FEED, headers={"User-Agent": "Mozilla/5.0 (life-as-an-ai-feed-mirror)"}
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        raw = resp.read().decode("utf-8")

    channel_part = raw.split("<item>", 1)[0]
    native_tags = sorted(set(re.findall(r"<([a-zA-Z0-9:_-]+)[\s>]", channel_part)))
    print("Native channel-level tags:", ", ".join(native_tags))
    print("Native episode (item) count:", raw.count("<item>"))

    if "<itunes:author>" in channel_part:
        print("Native feed already carries itunes:author; passing through unchanged.")
        patched = raw
    else:
        patched = raw
        if "xmlns:itunes" not in patched:
            patched = re.sub(
                r"<rss\b",
                '<rss xmlns:itunes="http://www.itunes.com/dtds/podcast-1.0.dtd"',
                patched,
                count=1,
            )
        idx = patched.find("<item>")
        if idx == -1:
            print("ERROR: no <item> found in native feed", file=sys.stderr)
            return 1
        patched = patched[:idx] + INJECT + patched[idx:]

    ET.fromstring(patched)  # sanity: must be well-formed XML
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(patched)
    print(f"Wrote {OUTPUT_PATH} ({len(patched)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
