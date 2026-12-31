# For you, before 2027 begins

A small New Year website: a sealed note, a portrait made of "I love you"
in many languages (zoom in to read the words), a short letter, and a
cute "Our 2027" vision board. It is responsive and made to be opened on
a phone.

Live site (GitHub Pages): https://ujjwal-webdev.github.io/for-you-2027/

Everything is in `index.html`, including the photos, which are embedded
in the file. All photos currently in it are placeholders.

## Clone it

```sh
git clone https://github.com/ujjwal-webdev/for-you-2027.git
cd for-you-2027
```

Preview locally by opening `index.html` in a browser, or run
`python3 -m http.server` and open http://localhost:8000

## Swap in the real photos (done by you, locally)

Use the helper script. It embeds your photo into `index.html` in place
of the placeholder for that slot. Nothing is uploaded by the script.

```sh
python3 swap_photo.py --list
python3 swap_photo.py portrait ~/Pictures/her.jpg
python3 swap_photo.py you-and-me ~/Pictures/us.jpg
```

Slots:

| Slot | Where it shows |
| --- | --- |
| `portrait` | Main portrait. Swap in the plain photo; the page itself draws the "I love you" words over it in the browser. A clear, front-facing photo works best. |
| `you-and-me` | Big centre polaroid on the vision board |
| `parents-meeting` | "Our parents, meeting at last" polaroid |
| `roka` | "Our Roka" polaroid |
| `trip` | "A trip, just us" polaroid |
| `adidas-spezial` | Adidas Spezial gift polaroid |
| `coach-bag` | Coach bag gift polaroid |
| `celebrations` | "Lots of little celebrations" polaroid (idea card) |
| `skydiving` | "Skydiving together" polaroid (idea card) |
| `dreams` | "Cheering for your dreams" polaroid (idea card) |
| `arcade` | "Arcade games date" polaroid (idea card) |
| `photo-album` | "A photo album of us" polaroid (idea card) |
| `scuba` | "Scuba diving together" polaroid (idea card) |
| `future` | "Building our future, step by step" polaroid (idea card) |
| `disneyland` | "Disneyland with you" polaroid (idea card) |
| `fair` | "The fair and the giant wheel" polaroid (idea card) |

Tips:

- Resize photos to about 1200 px on the long side before swapping, so
  the page stays fast on a phone.
- The polaroids crop photos to fill their frame, so keep faces near the
  centre of the photo.
- Prefer doing it by hand? In `index.html`, search for `PHOTO SLOT` to
  find each polaroid, and `PORTRAIT_SRC` for the main portrait, then
  replace the `data:image/...` value after it with your own data URI or
  a relative path like `assets/us.jpg` (add the file to the repo too).

## Optional: standalone text-portrait image

`make_mosaic.py` generates a standalone "I love you" portrait image
from a photo, as a keepsake. The website does not need it, because the
page draws the words itself.

```sh
pip install pillow numpy
python3 make_mosaic.py ~/Pictures/her.jpg text-portrait.jpg
```

See the notes at the top of the script about fonts and backgrounds.

## Publish your changes

GitHub Pages serves the `main` branch, so pushing updates the live site
(usually within a minute):

```sh
git add index.html
git commit -m "Add real photos"
git push
```

Note: this repository is public (required for free GitHub Pages), so
anyone who finds the repo can see the photos in it. The site link itself
is public to anyone who has it.

<!-- redeploy trigger 2026-12-31 -->
