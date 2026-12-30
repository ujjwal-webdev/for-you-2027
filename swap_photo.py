#!/usr/bin/env python3
"""Swap one placeholder photo in index.html for a real photo, locally.

Usage:
    python3 swap_photo.py <slot> <path-to-photo>
    python3 swap_photo.py --list

Example:
    python3 swap_photo.py portrait ~/Pictures/her.jpg
    python3 swap_photo.py you-and-me ~/Pictures/us.jpg

The photo is embedded into index.html as a data URI, so the site stays a
single self-contained file. Nothing is uploaded anywhere by this script.
Tip: resize very large photos first (about 1200 px on the long side is
plenty) so the page stays fast on her phone.
"""

import base64
import mimetypes
import re
import sys
from pathlib import Path

# slot name -> marker text that appears just before that photo in index.html
SLOTS = {
    "portrait": None,  # special: the PORTRAIT_SRC variable
    "parents-meeting": "PHOTO SLOT: parents meeting",
    "roka": "PHOTO SLOT: our Roka",
    "trip": "PHOTO SLOT: a trip together",
    "you-and-me": "PHOTO SLOT: the two of them, centre of the board",
    "adidas-spezial": "PHOTO SLOT: her Adidas Spezial gift",
    "coach-bag": "PHOTO SLOT: her Coach bag",
    "celebrations": "PHOTO SLOT: little celebrations",
    "skydiving": "PHOTO SLOT: skydiving together",
    "dreams": "PHOTO SLOT: supporting dreams",
    "arcade": "PHOTO SLOT: arcade games date",
    "photo-album": "PHOTO SLOT: photo album of us",
    "scuba": "PHOTO SLOT: scuba diving together",
    "future": "PHOTO SLOT: building our future",
    "disneyland": "PHOTO SLOT: Disneyland together",
    "fair": "PHOTO SLOT: fair festival and the giant wheel",
}

DATA_URI = re.compile(r"data:image/[a-zA-Z0-9.+-]+;base64,[A-Za-z0-9+/=]+")


def main() -> int:
    if len(sys.argv) == 2 and sys.argv[1] == "--list":
        print("Slots:", ", ".join(SLOTS))
        return 0
    if len(sys.argv) != 3 or sys.argv[1] not in SLOTS:
        print(__doc__)
        print("Slots:", ", ".join(SLOTS))
        return 2

    slot, photo_path = sys.argv[1], Path(sys.argv[2]).expanduser()
    if not photo_path.is_file():
        print(f"No such file: {photo_path}")
        return 1

    mime, _ = mimetypes.guess_type(photo_path.name)
    if not mime or not mime.startswith("image/"):
        print(f"That does not look like an image file: {photo_path}")
        return 1
    if photo_path.stat().st_size > 3_000_000:
        print("Warning: photo is over 3 MB. Consider resizing it first "
              "(about 1200 px on the long side is plenty).")

    data_uri = "data:{};base64,{}".format(
        mime, base64.b64encode(photo_path.read_bytes()).decode("ascii"))

    index = Path(__file__).with_name("index.html")
    html = index.read_text(encoding="utf-8")

    if slot == "portrait":
        pattern = re.compile(r'(var PORTRAIT_SRC = ")data:image/[^"]+(")')
        html, n = pattern.subn(lambda m: m.group(1) + data_uri + m.group(2), html, count=1)
    else:
        marker = SLOTS[slot]
        start = html.find(marker)
        if start == -1:
            print(f"Could not find slot marker in index.html: {marker}")
            return 1
        match = DATA_URI.search(html, start)
        if not match:
            print(f"Could not find the placeholder image after: {marker}")
            return 1
        html = html[:match.start()] + data_uri + html[match.end():]
        n = 1

    if n != 1:
        print("Swap failed, index.html was not changed.")
        return 1
    index.write_text(html, encoding="utf-8")
    print(f"Done: '{slot}' now uses {photo_path.name}.")
    print("Preview index.html in your browser, then commit and push.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
