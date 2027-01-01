# GRT Site

The website of the GRT programs: plain HTML and CSS, no script, nothing loaded from another server.

Published at https://gurtyeahthatguy.github.io/GRT.Site/ from the `main` branch.

| Page | About |
|---|---|
| `index.html` | The family |
| `office.html` | GRT Office |
| `sentry.html` | GRT Sentry |
| `bible.html` | GRT Bible |
| `os.html` | GRT Snek OS and GRT Chik OS |

## Looking at it

```bash
python3 -m http.server 8140 --directory .
```

## The pictures

The logo in `img/` (`grt-logo.svg`, `grt-mark.svg`, `grt-lockup.svg`) is traced from a hand drawing. The hens are the same drawing, dressed by `tools/draw.py` with the props of GRT Video. The folders `GRT Logo` and `GRT Video` must sit beside this one:

```bash
python3 tools/draw.py
```

The program icons are copied from each repository's `src-tauri/icons/128x128.png`, the two system logos from `GRT Snek-Chik OS/assets`.

## A new version

The download links name the version in full. For a new release, replace the old version number in the page of that program.

## Contributors

The section `#people` in `index.html` holds one `<a class="person">` per person. Photos go in `img/people/`, square, at least 224 pixels, saved here rather than linked from GitHub, so the page still loads nothing from another server. `img/person.svg` stands in for a missing photo.
