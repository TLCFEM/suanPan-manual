#  Copyright (C) 2022-2027 Theodore Chang
#
#  This program is free software: you can redistribute it and/or modify
#  it under the terms of the GNU General Public License as published by
#  the Free Software Foundation, either version 3 of the License, or
#  (at your option) any later version.
#
#  This program is distributed in the hope that it will be useful,
#  but WITHOUT ANY WARRANTY; without even the implied warranty of
#  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
#  GNU General Public License for more details.
#
#  You should have received a copy of the GNU General Public License
#  along with this program.  If not, see <https://www.gnu.org/licenses/>.

"""Convert GitBook embed tags into HTML iframes."""

from __future__ import annotations

import html
import re
from urllib.parse import parse_qs, urlparse

# GitBook uses ``{% embed url="..." %}`` blocks. Python-Markdown leaves the
# tag as text inside a paragraph, while the minified Zensical output may omit
# surrounding whitespace.
_BLOCK_PATTERN = re.compile(
    r'<p>\s*\{%\s*embed\s+url=(?:"(?P<quoted>[^"]*)"|&quot;(?P<encoded>.*?)&quot;)\s*%\}\s*</p>',
    re.IGNORECASE,
)
_TOKEN_PATTERN = re.compile(
    r'\{%\s*embed\s+url=(?:"(?P<quoted>[^"]*)"|&quot;(?P<encoded>.*?)&quot;)\s*%\}',
    re.IGNORECASE,
)


def _youtube(url: str) -> tuple[str, bool] | None:
    """Return the video id and whether the link is a Short."""
    parsed = urlparse(url if "//" in url else f"https://{url}")
    host = parsed.netloc.lower().removeprefix("www.")
    parts = [part for part in parsed.path.split("/") if part]

    if host == "youtu.be" and parts:
        return parts[0], False

    if host in {"youtube.com", "m.youtube.com", "music.youtube.com"}:
        if len(parts) >= 2 and parts[0] in {"embed", "live", "shorts"}:
            return parts[1], parts[0] == "shorts"
        if parts == ["watch"]:
            video = parse_qs(parsed.query).get("v", [None])[0]
            if video:
                return video, False

    return None


def _iframe(url: str) -> str:
    url = html.unescape(url)
    source = html.escape(url, quote=True)
    video = _youtube(url)

    if video is not None:
        video_id, is_short = video
        width, height = ("315", "560") if is_short else ("560", "315")
        source = html.escape(
            f"https://www.youtube.com/embed/{video_id}",
            quote=True,
        )
        return (
            f'<iframe width="{width}" height="{height}" src="{source}" '
            'title="YouTube video player" frameborder="0" '
            'allow="accelerometer; autoplay; clipboard-write; encrypted-media; '
            'gyroscope; picture-in-picture; web-share" allowfullscreen></iframe>'
        )

    return (
        f'<iframe src="{source}" width="800" height="400" '
        'style="border: 1px solid #ccc" frameborder="0"></iframe>'
    )


def _replace(match: re.Match[str]) -> str:
    return _iframe(match.group("quoted") or match.group("encoded") or "")


def replace_embeds(text: str) -> tuple[str, int]:
    """Replace every GitBook embed tag in ``text`` with an iframe."""
    text, blocks = _BLOCK_PATTERN.subn(_replace, text)
    text, tokens = _TOKEN_PATTERN.subn(_replace, text)
    return text, blocks + tokens
