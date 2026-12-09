"""Public, content-addressed copies of reviewed binary inputs.

TrZ-OIE ships without a vendor binary mirror: when ``origin`` is empty every
caller falls back to the upstream URL recorded in the pin, and the SHA256 check
still gates the download.
"""
from __future__ import annotations

import json
import os
from pathlib import Path
import re

from pm.downloader import Source
from pm.index_config import npm_registry, npm_registry_url

_LAYOUT = json.loads(Path(__file__).with_name("artifact-mirror.json").read_text(encoding="utf-8-sig"))
KEY_PREFIX = _LAYOUT["prefix"]
PUBLIC_PREFIX = (_LAYOUT["origin"] + "/" + KEY_PREFIX) if _LAYOUT.get("origin") else ""


def object_key(sha256: str) -> str:
    if not isinstance(sha256, str) or not re.fullmatch(r"[a-f0-9]{64}", sha256):
        raise ValueError("A pinned input requires a full lowercase SHA256")
    return KEY_PREFIX + sha256


def mirror_url(sha256: str) -> str:
    """Mirror URL for a pinned object, or "" when this install has no mirror."""
    object_key(sha256)
    return PUBLIC_PREFIX + sha256 if PUBLIC_PREFIX else ""


def pinned_source(url: str, dest: Path, sha256: str) -> Source:
    archive = mirror_url(sha256)
    # The lock records registry.npmjs.org; a user's npm mirror serves the same pinned bytes (#123132).
    mirrored = npm_registry_url(url, os.environ)
    # A LAN registry is often plain http (#150032). Only its rewritten URL may use it.
    registry = npm_registry(os.environ) if mirrored != url else ""
    fallbacks = (archive,) if archive and archive != mirrored else ()
    return Source(mirrored, dest, sha256, fallbacks=fallbacks,
                  http_mirror=registry if registry.startswith("http://") else "")
