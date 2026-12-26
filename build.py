"""Generate six static pages and their local assets."""
import hashlib
import pathlib
import shutil
import subprocess
import sys
from html import escape as e

ROOT = pathlib.Path(__file__).resolve().parent
OUT = ROOT / "public"
sys.path.insert(0, str(ROOT / "src"))
import content as C
from diagram import layers


def arrow(direction='right'):
    return f'<svg class="arrow {direction}" width="20" height="20" viewBox="0 0 20 20" aria-hidden="true"><path d="M2 10h15m-6-6 6 6-6 6" stroke="currentColor" stroke-width="1.6" fill="none"/></svg>'


def compare(l):
    rows = ''.join(f'<tr><td>{x[l]}{arrow()}</td><td>{y[l]}</td></tr>' for x, y in C.comparison)
    return f'<table><thead><tr><th scope="col">{C.before[l]}</th><th scope="col">{C.after[l]}</th></tr></thead><tbody>{rows}</tbody></table>'


def heading(lines):
    return '<h1>' + '<br>'.join(map(e, lines)) + '</h1>'


def profile(l):
    jobs = ''
    for start, end, job, place, lines in C.jobs:
        body = ''.join(f'<li>{s[l]}</li>' for s in lines)
        jobs += f"""<article class="job">
        <div class="date">{start} – {end or C.now[l]}</div>
        <div><h3>{job[l]}</h3><p class="place">{place[l]}</p><ul>{body}</ul></div></article>"""
    samples = ''
    for slug, title, desc in C.projects:
        url = C.BASE + slug + '/'
        if slug == 'ai-memory-watch' and l != 'ko':
            url += l + '.html'
        samples += f'<a class="sample" href="{url}"><strong>{title[l]}</strong><span>{desc[l]}</span>{arrow("out")}</a>'
    return f"""
    <section class="hero">
      <div class="wrap intro">
        <div><div class="eyebrow">{C.title[l]}</div>{heading(C.hero[l])}
          <p class="lead">{C.intro[l]}</p>
          <div class="actions"><a class="primary" href="platform/">{C.read[l]}{arrow()}</a>
          <a class="secondary" href="#experience">{C.more[l]}{arrow('down')}</a></div>
        </div>
        {layers(C.layers[l]).strip()}
      </div>
    </section>
    <section id="case" class="wrap feature">
      <div class="eyebrow">{C.case[l]}</div>
      <div class="feature-grid">
        <div><h2>{C.case_title[l]}</h2><p>{C.problem[l]}</p></div>
        {compare(l)}
        <a class="under" href="platform/">{C.case_link[l]}{arrow()}</a>
      </div>
    </section>
    <section id="experience" class="wrap section">
      <h2>{C.career[l]}</h2><div>{jobs}
      <div class="job"><strong>{C.edu[l]}</strong><div>{C.degree[l]}<br>{C.languages[l]}</div></div></div>
    </section>
    <section id="work" class="wrap section">
      <h2>{C.work[l]}</h2>
      <div><p class="note">{C.samples_note[l]}</p>{samples}</div>
    </section>"""


def study(l):
    steps = ''.join(f'<li><strong>{t[l]}</strong>{d[l]}</li>' for t, d in C.steps)
    decisions = ''.join(f'<article><h3>{t[l]}</h3><p>{d[l]}</p></article>' for t, d in C.decisions)
    return f"""
    <div class="hero">
      <div class="wrap case-top">
        <div class="eyebrow">{C.case[l]} &nbsp; / &nbsp; {C.since[l]}</div>
        {heading(C.headline[l])}
        <p class="lead">{C.problem[l]}</p>
      </div>
    </div>
    <div class="wrap study">
      <section class="section"><h2>{C.role[l]}</h2><div><p>{C.role_body[l]}</p>{compare(l)}</div></section>
      <section class="flow"><h2>{C.workflow[l]}</h2><ol>{steps}</ol></section>
      <section class="section"><h2>{C.decisions_title[l]}</h2><div>{decisions}</div></section>
      <section class="section"><h2>{C.outcome[l]}</h2>
        <div><p>{C.outcome_body[l]}</p><p class="note">{C.note[l]}</p>
          <a class="under" href="../">{arrow("left")}{C.back[l]}</a></div>
      </section>
    </div>"""


def page(l, detail):
    code, prefix, _ = C.LANGS[l]
    home = '../' if detail else './'
    root = home + ('../' if prefix else '')
    path = 'platform/' if detail else ''
    title = (C.case_title if detail else C.title)[l] + ' | DWLDW'
    desc = e((C.problem if detail else C.intro)[l])
    canonical = C.BASE + prefix + path
    lang_links, alternatives = [], []
    for key, (lang, folder, label) in C.LANGS.items():
        current = ' aria-current="page"' if l == key else ''
        lang_links.append(f'<a lang="{lang}" href="{root}{folder}{path}"{current}>{label}</a>')
        alternatives.append(f'<link rel="alternate" hreflang="{lang}" href="{C.BASE}{folder}{path}">')
    markup = f"""<!doctype html>
<html lang="{code}">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canonical}">
{''.join(alternatives)}
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">
<meta property="og:type" content="website"><meta property="og:url" content="{canonical}">
<meta property="og:image" content="{C.BASE}img/og-{l}.png?v=2">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{root}img/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{root}style.css?v=2">
</head>
<body>
<a class="skip" href="#main">{C.skip[l]}</a>
<header class="wrap">
  <a class="brand" href="{home}"><img width="31" height="31" alt="" src="{root}img/favicon.svg">DWLDW</a>
  <nav><a href="{home}platform/">{C.case[l]}</a><a href="{home}#experience">{C.career[l]}</a><a href="{home}#work">{C.work[l]}</a></nav>
  <div class="langs">{''.join(lang_links)}</div>
</header>
<main id="main">{study(l) if detail else profile(l)}</main>
<footer><div class="wrap"><a href="{C.GH}">DWLDW &nbsp; / &nbsp; GitHub {arrow("out")}</a>
  <div>{C.disclosure[l]}<br>{C.ai[l]}</div></div></footer>
</body></html>"""
    return "\n".join(line.rstrip() for line in markup.splitlines()) + "\n"


def fonts(pages):
    folder = OUT / 'fonts'
    folder.mkdir(exist_ok=True)
    cache = ROOT / '.fontcache'
    cache.mkdir(exist_ok=True)
    src = ROOT / 'fonts-src'
    shutil.copy(ROOT / 'src/OFL-IBM-Plex.txt', folder)
    for lang, family in [('kr', 'KR'), ('sc', 'SC')]:
        text = pages['zh'] if lang == 'sc' else pages['ko'] + pages['en']
        chars = ''.join(sorted(set(text + ''.join(map(chr, range(32, 127))) + '·–—“”‘’…←→×')))
        key = hashlib.sha256(chars.encode()).hexdigest()[:12]
        for weight, style in [(400, 'Regular'), (700, 'Bold')]:
            name = f'{lang}-{weight}'
            ttf = src / f'IBMPlexSans{family}-{style}.ttf'
            hit = cache / f'{name}-{key}.woff2'
            if not hit.exists():
                txt = cache / f'{name}.txt'
                txt.write_text(chars, 'utf-8')
                subprocess.run([sys.executable, '-m', 'fontTools.subset', str(ttf),
                    f'--text-file={txt}', '--flavor=woff2', '--layout-features=kern,liga,zero',
                    '--no-hinting', f'--output-file={hit}'], check=True)
            shutil.copy(hit, folder / f'{name}.woff2')


def main():
    pages = {}
    for l, (_, prefix, _) in C.LANGS.items():
        pages[l] = ''
        for detail in [False, True]:
            target = OUT / prefix / ('platform' if detail else '')
            target.mkdir(parents=True, exist_ok=True)
            markup = page(l, detail)
            pages[l] += markup
            (target / 'index.html').write_text(markup, 'utf-8')
    fonts(pages)
    shutil.copy(ROOT / 'src/style.css', OUT)
    (OUT / 'img').mkdir(exist_ok=True)
    for name in ['favicon.svg', 'og-ko.png', 'og-zh.png', 'og-en.png']:
        shutil.copy(ROOT / 'img' / name, OUT / 'img' / name)
    (OUT / '.nojekyll').touch()
    (OUT / '404.html').write_text('<!doctype html><html lang="en"><title>DWLDW</title><meta charset="utf-8"><meta http-equiv="refresh" content="0;url=/"><a href="/">DWLDW</a></html>', 'utf-8')


if __name__ == '__main__':
    main()
