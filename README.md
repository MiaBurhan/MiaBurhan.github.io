# Burhan — Ice-blue CRT Portfolio

A retro CRT-monitor portfolio with all of its logic written in **Python**. No build step, free on GitHub Pages.

```
index.html        page structure (nav keys sit on the monitor's top bezel)
css/style.css     CRT monitor, pixel UI, snow, animations
py/projects.py    YOUR DATA: SITE (email/links), PROJECTS list, pixel sprites
py/main.py        behaviour: navigation, project pager, monitor buttons
```

## How Python runs in the browser
Browsers can't run Python by themselves, so `index.html` loads [Brython](https://brython.info) (a Python
interpreter for the browser) from the jsDelivr CDN, pinned to version 3.12.4. It then runs `py/main.py`.
HTML and CSS stay because they are what the browser itself reads. The only JavaScript left is the
Brython loader.

## Deploy to https://MiaBurhan.github.io/
1. On GitHub create a **public** repository named exactly `MiaBurhan.github.io`.
2. Upload everything in this folder (keep the `css/` and `py/` folders) — or `git push` it.
3. Repo → **Settings → Pages** → *Build and deployment* → **Deploy from a branch** → branch `main`, folder `/ (root)` → Save.
4. Wait about a minute, then open https://MiaBurhan.github.io/

## Make it yours
- `py/projects.py` → `SITE`: set your real email, GitHub and LinkedIn URLs (marked `TODO`).
- `py/projects.py` → `PROJECTS`: replace each placeholder description, tech list and repo link; delete `'placeholder': True`.
- `index.html`: search for `EDIT` to change the intro text.

## Add a project
Copy any dict inside `PROJECTS`, paste it at the end of the list and change the fields. Pages, dots and the
"PROJECT 01 / 05" counter update by themselves. Set `'demo': 'https://…'` to show a LIVE DEMO button
(`'demo': None` = no button). `'icon'` is a key of `SPRITES`; add your own sprite there.

## Preview locally
Brython loads `py/main.py` over HTTP, so opening `index.html` by double-click will not work. Run this in the folder:

    python -m http.server

then visit http://localhost:8000

## Notes
- No scrollbars: the monitor is sized from the window, and `fit()` in `main.py` shrinks a screen's text if a long description would overflow.
- Monitor buttons: **BRT** cycles brightness · **FX** turns scanlines/glow on or off · **ON/OFF** powers the screen down and up.
- Keyboard: ← / → change project while the Projects screen is open.
