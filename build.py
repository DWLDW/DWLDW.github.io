#!/usr/bin/env python3
"""Static site generator: python build.py  ->  ./public (ko at /, en at /en/, zh at /zh/)."""
import hashlib, html, json, pathlib, re, shutil, subprocess, sys
ROOT = pathlib.Path(__file__).parent
sys.path.insert(0, str(ROOT / "src"))
import content as C
OUT = ROOT / "public"
G = None
if "--with-games" in sys.argv:   # optional, unpublished section kept out of the repository
    import games_private as G
LANGS = {"ko": ("ko", ""), "en": ("en", "en/"), "zh": ("zh-CN", "zh/")}
NAMES = {"ko": "한", "en": "EN", "zh": "中"}
e = html.escape
FACTS = json.loads((ROOT / "src/facts.json").read_text("utf-8"))   # inspection lines per item, filled from repo results

def stamp(l):
    a, b, c = C.ui["stamp"][l]
    size = 34 if l == "ko" else (34 if l == "zh" else 25)
    rough = '<filter id="ink"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="4"/><feColorMatrix values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -3.4 2.55"/><feComposite in="SourceGraphic" operator="in"/></filter>'
    return (f'<svg class="stamp" viewBox="0 0 200 200" role="img" aria-label="{e(" ".join((a,b,c)))}"><defs>{rough}</defs>'
            f'<g filter="url(#ink)" fill="none" stroke="currentColor"><circle cx="100" cy="100" r="92" stroke-width="6"/><circle cx="100" cy="100" r="80" stroke-width="2"/>'
            f'<path d="M27 72H173M27 128H173" stroke-width="2.5"/><g fill="currentColor" stroke="none" text-anchor="middle" font-family="Plex KR,Plex SC,sans-serif" font-weight="700">'
            f'<text x="100" y="59" font-size="{size-8}">{e(a)}</text><text x="100" y="113" font-size="{size+4}">{e(b)}</text><text x="100" y="156" font-size="{size-10}">{e(c)}</text></g></g></svg>')

def flow(l):
    s = [x[l] for x in C.flow["steps"]]; w, gap, x0 = 196, 36, 34
    p = [f'<div class="flow" tabindex="0" role="region" aria-label="{e(C.flow["aria"][l])}"><svg viewBox="0 0 1192 270" role="img" aria-label="{e(C.flow["aria"][l])}"><g fill="none" stroke="var(--ink)" stroke-width="2">']
    for i in range(5):
        x = x0 + i * (w + gap)
        p.append(f'<rect x="{x}" y="36" width="{w}" height="84" fill="var(--tint)"/>')
        if i < 4: p.append(f'<path d="M{x+w} 78h{gap-9}m-9-8l9 8-9 8"/>')
    for i in (0, 2):
        x = x0 + i * (w + gap) + w / 2
        p.append(f'<path d="M{x} 120v66m-8-10l8 10 8-10" stroke="var(--stamp)" stroke-width="3"/>')
    p.append(f'<rect x="{x0}" y="188" width="1124" height="50" fill="var(--ink)"/></g>')
    for i, t in enumerate(s):
        x = x0 + i * (w + gap)
        p.append(f'<text x="{x+14}" y="60" font-size="14" style="fill:var(--ink-soft);font-family:Plex Mono">{i+1}</text><text x="{x+w/2}" y="90" font-size="{20 if l!="en" else 18}" font-weight="700" text-anchor="middle">{e(t)}</text>')
    p.append(f'<text x="{x0+20}" y="219" font-size="17" style="fill:var(--on-ink)">{e(C.flow["ledger"][l])}</text></svg></div>')
    return "".join(p)

def head(l, title, desc, path, depth):
    code, _ = LANGS[l]; up = "../" * depth
    alts = "".join(f'<link rel="alternate" hreflang="{LANGS[k][0]}" href="{C.BASE}{LANGS[k][1]}{path}">' for k in LANGS)
    return f'''<!doctype html><html lang="{code}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(title)}</title><meta name="description" content="{e(desc)}">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:type" content="website"><meta property="og:url" content="{C.BASE}{LANGS[l][1]}{path}"><meta property="og:image" content="{C.BASE}img/og-{l}.png"><meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="{C.BASE}{LANGS[l][1]}{path}">{alts}<link rel="icon" href="{up}img/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="{up}style.css">
<script>try{{var p=localStorage.paper;if(!p&&matchMedia("(prefers-color-scheme:dark)").matches)p="carbon";if(p)document.documentElement.dataset.paper=p}}catch(e){{}}</script></head><body><a class="skip" href="#main">{e(C.ui["skip"][l])}</a><div class="sheet">'''

def bar(l, path, depth):
    u, up = C.ui, "../" * depth
    langs = "".join(f'<a href="{up}{LANGS[k][1]}{path}" lang="{LANGS[k][0]}"{" aria-current=page" if k==l else ""}>{NAMES[k]}</a>' for k in LANGS)
    papers = "".join(f'<button type="button" data-set="{k}" style="--c:{c}" aria-label="{e(u[k][l])}" title="{e(u[k][l])}" aria-pressed="false"></button>' for k, c in (("white","#f8faf8"),("pink","#fbe6e9"),("yellow","#fbf3cd"),("carbon","#111a3a")))
    return f'''<header class="formbar"><div class="f-who"><span class="lab">{e(u["who"][l])}</span><b class="mono">DWLDW</b></div><div class="f-no"><span class="lab">{e(u["no"][l])}</span><span class="mono">2027-001</span></div><div class="f-date"><span class="lab">{e(u["date"][l])}</span><time class="mono" datetime="{FACTS["issued"]}">{FACTS["issued"]}</time></div><nav class="langs" aria-label="Language">{langs}</nav><div class="papers" role="group" aria-label="{e(u["paper"][l])}">{papers}</div></header>'''

JS = '''<script>(function(){var r=document.documentElement,b=[].slice.call(document.querySelectorAll("[data-set]"));function m(){var p=r.dataset.paper||"white";b.forEach(function(x){x.setAttribute("aria-pressed",x.dataset.set===p)})}b.forEach(function(x){x.onclick=function(){r.dataset.paper=x.dataset.set;try{localStorage.paper=x.dataset.set}catch(e){}m()}});m()})()</script>'''

def index(l):
    u = C.ui; up = "../" if l != "ko" else ""; d = 0 if l == "ko" else 1
    h = [head(l, C.meta["title"][l], C.meta["desc"][l], "", d), bar(l, "", d), '<main id="main">']
    h.append(f'<div class="hero"><h1>{"".join(f"<span class=row>{e(x[l])}</span>" for x in C.hero["h"])}</h1><p>{e(C.hero["p"][l])}</p>{stamp(l)}</div><hr class="perf">')
    h.append(f'<section id="items"><h2>{e(C.items_h[l])}</h2><p class="lead">{e(C.items_p[l])}</p><ol class="items">')
    for n, it in enumerate(C.items, 1):
        live, repo = f'{C.BASE}{it["id"]}/', f'{C.GH}/{it["id"]}'
        if it["id"] == "ai-memory-watch" and FACTS.get("memory_lang", {}).get(l): live += FACTS["memory_lang"][l]
        chk = "".join(f"<li{' class=weak' if c.get('weak') else ''}>{e(c[l])}</li>" for c in FACTS["items"][it["id"]])
        h.append(f'''<li class="item"><div class="shot"><a href="{live}" tabindex="-1" aria-hidden="true"><img src="{up}img/{it["id"]}{"-"+l if (ROOT/"img"/(it["id"]+"-"+l+".webp")).exists() else ""}.webp" alt="" width="800" height="500" loading="lazy"></a></div><div class="body"><span class="pn">{e(it["spec"][l])}</span><h3>{e(it["name"][l])}</h3><p>{e(it["p"][l])}</p><div class="act"><a class="btn main" href="{live}">{e(u[it["kind"]][l])}</a><a class="btn" href="{repo}">{e(u["code"][l])}</a></div></div><div class="check"><b>{e(u["check"][l])}</b><ul>{chk}</ul></div></li>''')
    h.append('</ol></section><hr class="perf">')
    h.append(f'<section id="case"><h2>{e(C.case_h[l])}</h2><p class="lead">{e(C.case_p[l])}</p>{flow(l)}{facts(l)}<div class="act" style="margin-top:32px"><a class="btn main" href="platform/">{e(C.case_btn[l])}</a></div></section><hr class="perf">')
    h.append(games(l, up))
    h.append(f'<section id="record"><h2>{e(C.rec_h[l])}</h2><table class="ledger"><tbody>')
    for r in C.rec:
        bars = ""
        if "bars" in r:
            f = lambda v: C_unit(r["barunit"][l], v, l)
            bars = f'<p style="margin-top:20px;color:var(--ink-soft);font-size:15px">{e(r["barcap"][l])}</p><ul class="bars">' + "".join(f'<li><span>{e(a[l])}</span><i style="--v:{v/1.2:.0f}" data-v="{e(f(v))}"></i></li>' for a, v in r["bars"]) + "</ul>"
        h.append(f'<tr><td class="mono">{e(r["t"])}</td><td><strong>{e(r["h"][l])}</strong><p>{e(r["p"][l])}</p>{bars}</td></tr>')
    h.append(f'</tbody></table></section><hr class="perf"><section id="how"><h2>{e(C.how_h[l])}</h2><p class="lead">{e(C.how_p[l])}</p><table class="ledger"><tbody>')
    h += [f'<tr><td style="white-space:normal;width:34%"><strong>{e(a[l])}</strong></td><td>{e(b[l])}</td></tr>' for a, b in C.how]
    h.append(f'</tbody></table></section><hr class="perf"><section id="terms"><h2>{e(C.terms_h[l])}</h2><dl class="terms">{"".join(f"<div><dt>{e(a[l])}</dt><dd>{b[l]}</dd></div>" for a, b in C.terms)}</dl></section></main><footer>{e(C.foot[l])}</footer></div>{JS}</body></html>')
    return "".join(h)

def games(l, up):
    if not G: return ""
    g = "".join(f'<figure><img src="{up}img/{x["img"]}.webp" alt="" loading="lazy"><figcaption><h3>{e(x["name"][l])}</h3><p>{e(x["p"][l])}</p></figcaption></figure>' for x in G.games)
    return f'<section id="games"><h2>{e(G.games_h[l])}</h2><p class="lead">{e(G.games_p[l])}</p><div class="games">{g}</div></section><hr class="perf">'

def C_unit(fmt, v, l): return fmt.format(f"{v/10:g}" if l == "en" else v)
def facts(l): return '<div class="fact">' + "".join(f"<div><b>{e(a[l])}</b><span>{e(b[l])}</span></div>" for a, b in C.facts) + f'</div><p style="font-size:15px;color:var(--ink-soft);max-width:46em">{e(C.facts_note[l])}</p>'

def case(l):
    d = 1 if l == "ko" else 2
    h = [head(l, C.cs_title[l] + " · DWLDW", C.cs_intro[l][:150], "platform/", d), bar(l, "platform/", d), f'<main id="main"><a class="back" href="../#items">{e(C.ui["back"][l])}</a><section style="padding-top:34px"><h2 style="font-size:clamp(34px,5vw,64px)">{e(C.cs_title[l])}</h2><p class="lead">{e(C.cs_intro[l])}</p>{flow(l)}{facts(l)}</section><hr class="perf"><section><table class="ledger" style="margin-top:0;border-top:0"><tbody>']
    for t, p, w in C.cs_blocks:
        k, v = re.split(r":|：", w[l], maxsplit=1)
        h.append(f'<tr><td style="white-space:normal;width:32%"><h3>{e(t[l])}</h3></td><td><p style="margin:0">{e(p[l])}</p><p style="margin-top:16px"><b style="color:var(--stamp)">{e(k)}</b><br>{e(v.strip())}</p></td></tr>')
    h.append(f'</tbody></table></section></main><footer>{e(C.foot[l])}</footer></div>{JS}</body></html>')
    return "".join(h)

def fonts(pages):
    (OUT / "fonts").mkdir(parents=True, exist_ok=True)
    F = ROOT / "fonts-src"; text = {l: "".join(p) for l, p in pages.items()}; base = "".join(map(chr, range(32, 127))) + "·–—“”‘’…←→×"
    kr = sc = F; mo = F / "plex-mono/fonts/complete/woff2"
    jobs = [(kr/"IBMPlexSansKR-Regular.ttf","kr-400",text["ko"]+text["en"]),(kr/"IBMPlexSansKR-Bold.ttf","kr-700",text["ko"]+text["en"]),(sc/"IBMPlexSansSC-Regular.ttf","sc-400",text["zh"]+"中"),(sc/"IBMPlexSansSC-Bold.ttf","sc-700",text["zh"]+"中"),(mo/"IBMPlexMono-Regular.woff2","mono-400",""),(mo/"IBMPlexMono-SemiBold.woff2","mono-600","")]
    cache = ROOT / ".fontcache"; cache.mkdir(exist_ok=True); ps = []
    for src, name, t in jobs:
        chars = "".join(sorted(set(base + t))); key = hashlib.sha1((name + chars).encode()).hexdigest()[:12]; hit = cache / f"{name}-{key}.woff2"
        if not hit.exists():
            tf = cache / f"{name}.txt"; tf.write_text(chars, "utf-8")
            ps.append(subprocess.Popen([sys.executable, "-m", "fontTools.subset", str(src), f"--text-file={tf}", "--flavor=woff2", "--layout-features=kern,liga,zero", "--no-hinting", f"--output-file={hit}"]))
        jobs[jobs.index((src, name, t))] = (hit, name, t)
    if any(p.wait() for p in ps): sys.exit("font subset failed")
    for hit, name, _ in jobs: shutil.copy(hit, OUT / "fonts" / f"{name}.woff2")

def main():
    shutil.rmtree(OUT, ignore_errors=True); OUT.mkdir()
    pages = {}
    for l, (_, pre) in LANGS.items():
        a, b = index(l), case(l); pages[l] = (a, b)
        for path, t in ((pre + "index.html", a), (pre + "platform/index.html", b)):
            f = OUT / path; f.parent.mkdir(parents=True, exist_ok=True); f.write_text(t, "utf-8")
    shutil.copy(ROOT / "src/style.css", OUT / "style.css"); shutil.copytree(ROOT / "img", OUT / "img")
    if G:
        for x in G.games: shutil.copy(ROOT.parent / "_facts/game-shots" / (x["img"] + ".webp"), OUT / "img")
    (OUT / ".nojekyll").touch(); (OUT / "fonts").mkdir(exist_ok=True); shutil.copy(ROOT / "src/OFL-IBM-Plex.txt", OUT / "fonts")
    (OUT / "404.html").write_text('<!doctype html><meta charset=utf-8><meta http-equiv=refresh content="0;url=/"><a href="/">DWLDW</a>', "utf-8")
    fonts(pages); print("built", sum(1 for _ in OUT.rglob("*.*")), "files")
main()
