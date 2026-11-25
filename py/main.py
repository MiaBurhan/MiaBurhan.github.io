"""main.py — all behaviour, written in Python (runs in the browser through Brython).
Content lives in projects.py, markup in index.html, looks in css/style.css."""
from browser import document, window
from projects import PROJECTS, SITE, SPRITES

CLS = {'#': 'pg', '+': 'pd', 'a': 'pa'}   # sprite character -> CSS fill class
state = {'i': 0, 'lvl': 1}                # current project, brightness level


def Q(sel):
    return document.select_one(sel)


def QA(sel):
    return document.select(sel)


def pad(n):
    return str(n).zfill(2)


def sprite(rows, k=0.4):
    """Draw a sprite (list of strings) as crisp pixel-art SVG; k = em per pixel."""
    paths = {}
    for y, row in enumerate(rows):
        for x, c in enumerate(row):
            if c in CLS:
                paths[c] = paths.get(c, '') + f'M{x} {y}h1v1h-1z'
    w, h = len(rows[0]), len(rows)
    body = ''.join(f'<path class="{CLS[c]}" d="{d}"/>' for c, d in paths.items())
    return (f'<svg class="sprite" viewBox="0 0 {w} {h}" width="{round(w * k, 2)}em" '
            f'height="{round(h * k, 2)}em" shape-rendering="crispEdges" aria-hidden="true">{body}</svg>')


def fit(el):
    """No scrollbars, no clipping: shrink the text until the content fits its box."""
    el.style.fontSize = ''
    size = float(window.getComputedStyle(el).fontSize[:-2])
    while (el.scrollHeight > el.clientHeight + 1 or el.scrollWidth > el.clientWidth + 1) and size > 9:
        size -= 1
        el.style.fontSize = f'{size}px'


# ---- 1. Static content from projects.py ----
Q('#avatar').innerHTML = '<img class="avatar-photo" src="images/burhan.jpeg" alt="">'
Q('#mail-art').innerHTML = sprite(SPRITES['mail'], 0.36)
Q('#prev').innerHTML = sprite(SPRITES['arrow'], 0.22)
Q('#next').innerHTML = sprite([r[::-1] for r in SPRITES['arrow']], 0.22)
for a in QA('[data-gh]'):
    a.href = SITE['github']
for a in QA('[data-li]'):
    a.href = SITE['linkedin']
Q('#email').href = 'mailto:' + SITE['email']
Q('#email').textContent = SITE['email']

# ---- 2. Projects viewer: pagination follows len(PROJECTS) automatically ----
card, count, dots = Q('#card'), Q('#count'), Q('#dots')


def swap():
    """Replay the pixelated scan-in transition on the project card."""
    card.classList.remove('swap')
    _ = card.offsetWidth             # force a reflow so the animation can restart
    card.classList.add('swap')


def dot(k, on):
    cur = ' aria-current="true"' if on else ''
    return f'<button class="dot" aria-label="Go to project {k + 1}"{cur}></button>'


def pick(k):
    def handler(ev):
        state['i'] = k
        draw()
    return handler


def draw():
    """Render the current project."""
    i, n = state['i'], len(PROJECTS)
    p = PROJECTS[i]
    title, desc, repo = p['title'], p['desc'], p['github']
    art = sprite(SPRITES[p['icon']], 0.4)
    # tag = '<span class="tag">PLACEHOLDER</span>' if p.get('placeholder') else ''
    tag = ''
    tech = ''.join(f'<li>{t}</li>' for t in p['tech'])
    demo = ''
    if p.get('demo'):
        url = p['demo']
        demo = f'<a class="btn alt" href="{url}" target="_blank" rel="noopener">Video</a>'
    num, total = pad(i + 1), pad(n)
    card.innerHTML = f'''
      <div class="meta"><span>{num}/{total}</span>{tag}</div>
      <div class="head">{art}<h2>{title}</h2></div>
      <div class="div"></div>
      <p>{desc}</p>
      <ul class="tech">{tech}</ul>
      <div class="links"><a class="btn" href="{repo}" target="_blank" rel="noopener">GITHUB REPO</a>{demo}</div>'''
    count.textContent = f'PROJECT {num} / {total}'
    dots.innerHTML = ''.join(dot(k, k == i) for k in range(n))
    for k, b in enumerate(QA('.dot')):
        b.bind('click', pick(k))
    swap()
    fit(card)


def go(step):
    state['i'] = (state['i'] + step) % len(PROJECTS)   # wraps around
    draw()


# ---- 3. Views: HOME + CONTACT share one sliding page; PROJECTS is its own screen ----
main, projects, track = Q('#main'), Q('#projects'), Q('.track')
navs = QA('.fore button')


def mark(view):
    for b in navs:
        on = b.getAttribute('data-view') == view
        b.setAttribute('aria-current', 'page' if on else 'false')


def refit():
    for el in (Q('#home'), Q('#contact'), card):
        fit(el)


def show(view):
    on_projects = view == 'projects'
    main.hidden = on_projects
    projects.hidden = not on_projects
    mark(view)
    if on_projects:
        swap()
    else:
        track.style.transform = 'translateY(-100%)' if view == 'contact' else 'none'
    refit()


def to(view):
    return lambda ev: show(view)


for b in navs:
    b.bind('click', to(b.getAttribute('data-view')))
for b in QA('[data-go]'):
    b.bind('click', to(b.getAttribute('data-go')))
Q('#prev').bind('click', lambda ev: go(-1))
Q('#next').bind('click', lambda ev: go(1))


def on_key(ev):
    """LEFT / RIGHT arrow keys change project while the Projects screen is open."""
    if projects.hidden:
        return
    if ev.key == 'ArrowLeft':
        go(-1)
    elif ev.key == 'ArrowRight':
        go(1)


document.bind('keydown', on_key)

# ---- 4. Monitor buttons ----
mon = Q('#mon')
LEVELS = [0.75, 1, 1.3]


def power(ev):
    off = mon.classList.toggle('off')
    Q('#pwr').setAttribute('aria-pressed', 'false' if off else 'true')


def bright(ev):
    state['lvl'] = (state['lvl'] + 1) % len(LEVELS)
    mon.style.setProperty('--br', str(LEVELS[state['lvl']]))


Q('#pwr').bind('click', power)
Q('#brt').bind('click', bright)
Q('#fx').bind('click', lambda ev: mon.classList.toggle('nofx'))

# ---- 5. Go ----
draw()
refit()
window.addEventListener('resize', lambda ev: refit())
try:
    window.document.fonts.ready.then(lambda *args: refit())   # re-fit once the pixel fonts have loaded
except Exception:
    pass