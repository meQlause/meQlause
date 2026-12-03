import os, random, textwrap, math
from xml.sax.saxutils import escape

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")
os.makedirs(OUT, exist_ok=True)
SANS = "'Segoe UI', Ubuntu, 'Helvetica Neue', Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Consolas, 'Liberation Mono', monospace"
BG, C1, C2, C3 = "#090c17", "#22d3ee", "#8b5cf6", "#ec4899"
RM = "@media (prefers-reduced-motion: reduce){*{animation:none!important}}"


def svg(w, h, body, css="", defs=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
            f'<defs>{defs}<style>text{{font-family:{SANS}}}.m{{font-family:{MONO}}}{css}{RM}</style></defs>{body}</svg>')


def save(name, s):
    p = os.path.join(OUT, name)
    open(p, "w", encoding="utf-8").write(s)
    assert len(s) < 60000, name
    return len(s)


def lin(i, stops=(C1, C2, C3), x2=1, y2=0):
    st = "".join(f'<stop offset="{k/(len(stops)-1):.2f}" stop-color="{c}"/>' for k, c in enumerate(stops))
    return f'<linearGradient id="{i}" x1="0" y1="0" x2="{x2}" y2="{y2}">{st}</linearGradient>'


def sweep_grad(i, period):
    return (f'<linearGradient id="{i}" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="{period}" y2="0" spreadMethod="repeat">'
            f'<stop offset="0" stop-color="{C1}"/><stop offset=".33" stop-color="{C2}"/>'
            f'<stop offset=".66" stop-color="{C3}"/><stop offset="1" stop-color="{C1}"/></linearGradient>')


GLOW = '<filter id="glow" x="-20%" y="-50%" width="140%" height="200%"><feGaussianBlur stdDeviation="7"/></filter>'
GRID = ('<pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse">'
        '<path d="M24 0H0V24" fill="none" stroke="#7c8cff" stroke-opacity=".07"/></pattern>')


def panel(w, h, r=18):
    return (f'<rect width="{w}" height="{h}" rx="{r}" fill="{BG}"/>'
            f'<rect width="{w}" height="{h}" rx="{r}" fill="url(#grid)"/>')


def header():
    w, h = 1000, 300
    random.seed(7)
    stars = ""
    css = ("@keyframes sh{to{transform:translateX(500px)}}"
           "@keyframes rise{0%{transform:translateY(0);opacity:0}20%{opacity:.9}100%{transform:translateY(-70px);opacity:0}}"
           "@keyframes scan{0%{transform:translateY(-10px);opacity:0}8%{opacity:.5}55%{transform:translateY(300px);opacity:.3}60%,100%{transform:translateY(300px);opacity:0}}"
           "@keyframes gl{0%{transform:translateY(0);opacity:0}15%{opacity:.8}100%{transform:translateY(110px);opacity:0}}"
           ".sh{animation:sh 6s linear infinite}.scan{animation:scan 8s ease-in-out infinite}"
           ".st{animation:rise var(--d) linear infinite;animation-delay:var(--l)}"
           ".gl{animation:gl 6s cubic-bezier(.5,0,1,1) infinite;animation-delay:var(--l)}"
           "")
    for _ in range(46):
        x, y = random.randint(10, 990), random.randint(20, 290)
        r = random.choice([.8, 1, 1.3, 1.8])
        col = random.choice([C1, C2, C3, "#fff"])
        d, l = random.uniform(5, 9), -random.uniform(0, 9)
        stars += f'<circle class="st" style="--d:{d:.1f}s;--l:{l:.1f}s" cx="{x}" cy="{y}" r="{r}" fill="{col}"/>'
    hz = 195
    vlines = "".join(f'<line x1="500" y1="{hz}" x2="{500+k*110}" y2="{h}" stroke="{C2}" stroke-opacity=".35"/>' for k in range(-9, 10))
    hlines = "".join(f'<line class="gl" style="--l:-{i*0.75:.2f}s" x1="0" x2="1000" y1="{hz}" y2="{hz}" stroke="{C1}" stroke-opacity=".5"/>' for i in range(8))
    words = ["Software Engineer", "TypeScript \u00b7 Node.js \u00b7 Go \u00b7 Blockchain", "from factory floor to production :D", "it works on my machine wkwkwk"]
    cw, slot = 15.6, 5
    total = slot * len(words)
    sdefs, sbody = "", ""
    for i, t in enumerate(words):
        n = len(t)
        wd = n * cw
        x0 = 500 - wd / 2
        a = i * slot / total * 100
        pc = lambda s: (i * slot + s) / total * 100
        css += (f"@keyframes t{i}{{0%,{pc(0):.2f}%{{opacity:0;transform:scaleX(0)}}"
                f"{pc(0.01):.2f}%{{opacity:1;transform:scaleX(0)}}{pc(1.8):.2f}%,{pc(4):.2f}%{{opacity:1;transform:scaleX(1)}}"
                f"{pc(4.3):.2f}%,100%{{opacity:0;transform:scaleX(1)}}}}"
                f"@keyframes c{i}{{0%,{pc(0):.2f}%{{opacity:0;transform:translateX(0)}}"
                f"{pc(0.01):.2f}%{{opacity:1;transform:translateX(0)}}{pc(1.8):.2f}%,{pc(4):.2f}%{{opacity:1;transform:translateX({wd:.1f}px)}}"
                f"{pc(4.3):.2f}%,100%{{opacity:0;transform:translateX({wd:.1f}px)}}}}"
                f".k{i}{{animation:t{i} {total}s linear infinite;transform-box:fill-box;transform-origin:left center}}"
                f".q{i}{{animation:c{i} {total}s linear infinite}}")
        sdefs += f'<clipPath id="cp{i}"><rect class="k{i}" x="{x0:.1f}" y="180" width="{wd:.1f}" height="50"/></clipPath>'
        sbody += (f'<g clip-path="url(#cp{i})"><text class="m" x="{x0:.1f}" y="215" font-size="26" fill="#cfe9ff" '
                 f'textLength="{wd:.1f}" lengthAdjust="spacing">{escape(t)}</text></g>'
                 f'<rect class="q{i}" x="{x0+2:.1f}" y="192" width="3" height="28" fill="{C1}" opacity="0"/>')
    css += "@media (prefers-reduced-motion: reduce){.k1,.k2,.k3,.q0,.q1,.q2,.q3{display:none}}"
    defs = (lin("bgl", ("#0f1530", BG), 0, 1) + sweep_grad("gs", 500) + GLOW + GRID + lin("ln", (C1, C2, C3))
            + '<clipPath id="pc"><rect width="1000" height="300" rx="24"/></clipPath>'
            + '<mask id="tm"><text x="500" y="150" text-anchor="middle" font-size="124" font-weight="800" letter-spacing="16" fill="#fff">ARDIAL</text></mask>'
            + '<radialGradient id="rg" cx=".5" cy=".45" r=".6"><stop offset="0" stop-color="#2a1b5e" stop-opacity=".55"/><stop offset="1" stop-color="#090c17" stop-opacity="0"/></radialGradient>'
            + sdefs)
    body = (f'<g clip-path="url(#pc)">{panel(w, h, 24)}<rect width="1000" height="300" fill="url(#rg)"/>'
            f'{vlines}{hlines}{stars}'
            f'<rect class="scan" width="1000" height="3" fill="url(#ln)"/>'
            f'<g mask="url(#tm)" filter="url(#glow)" opacity=".7"><rect class="sh" x="-500" width="2500" height="300" fill="url(#gs)"/></g>'
            f'<g mask="url(#tm)"><rect class="sh" x="-500" width="2500" height="300" fill="url(#gs)"/></g>'
            f'<text class="m" x="36" y="44" font-size="13" fill="{C1}" opacity=".8" letter-spacing="2">// meQlause</text>'
            f'<text class="m" x="964" y="44" font-size="13" fill="{C3}" opacity=".8" text-anchor="end" letter-spacing="2">github.com/meQlause</text>'
            f'{sbody}<rect x="300" y="250" width="400" height="2" rx="1" fill="url(#ln)" opacity=".6"/></g>')
    return svg(w, h, body, css, defs)


def heading(name, title, tag):
    w, h = 830, 56
    css = ("@keyframes sw{0%{transform:translateX(-200px)}100%{transform:translateX(830px)}}"
           ".sw{animation:sw 4.5s ease-in-out infinite}")
    defs = lin("g") + lin("fade", (C1, C2, C3)) + GRID + '<clipPath id="u"><rect x="24" y="46" width="782" height="2" rx="1"/></clipPath>'
    body = (f'{panel(w, h, 14)}'
            f'<rect x="0" y="14" width="4" height="22" rx="2" fill="url(#g)"/>'
            f'<text x="24" y="34" font-size="24" font-weight="700" letter-spacing="3" fill="url(#g)">{escape(title)}</text>'
            f'<text class="m" x="806" y="33" font-size="12" text-anchor="end" fill="#6b7aa8" letter-spacing="2">{escape(tag)}</text>'
            f'<rect x="24" y="46" width="782" height="2" rx="1" fill="#1b2240"/>'
            f'<g clip-path="url(#u)"><rect class="sw" x="0" y="44" width="200" height="6" fill="url(#g)"/></g>')
    return save(name, svg(w, h, body, css, defs))


def card(name, idx, title, desc, tags, accent, live=False):
    w, h = 410, 206
    lines = textwrap.wrap(desc, 54)
    assert len(lines) <= 3, name
    css = ("@keyframes run{to{stroke-dashoffset:-1000}}"
           ".run{animation:run 7s linear infinite;stroke-dasharray:220 780}"
           "@keyframes pulse{0%,100%{opacity:.35}50%{opacity:1}}.pl{animation:pulse 4s ease-in-out infinite}")
    defs = lin("g", accent) + lin("gv", accent, 0, 1) + GRID + GLOW
    d = "".join(f'<tspan x="24" dy="{0 if i == 0 else 20}">{escape(l)}</tspan>' for i, l in enumerate(lines))
    px, pills = 24, ""
    for t in tags:
        pw = len(t) * 7.3 + 18
        pills += (f'<rect x="{px:.1f}" y="164" width="{pw:.1f}" height="26" rx="13" fill="#141a33" stroke="url(#g)" stroke-opacity=".7"/>'
                  f'<text class="m" x="{px+pw/2:.1f}" y="181" font-size="12" text-anchor="middle" fill="#dbe7ff">{escape(t)}</text>')
        px += pw + 8
    body = (f'{panel(w, h)}'
            f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="17" fill="none" stroke="#252d52"/>'
            f'<rect class="run" x="1.5" y="1.5" width="{w-3}" height="{h-3}" rx="17" fill="none" stroke="url(#g)" stroke-width="2.5" pathLength="1000" filter="url(#glow)" opacity=".8"/>'
            f'<rect class="run" x="1.5" y="1.5" width="{w-3}" height="{h-3}" rx="17" fill="none" stroke="url(#g)" stroke-width="2" pathLength="1000" stroke-linecap="round"/>'
            f'<text class="m" x="24" y="38" font-size="12" letter-spacing="3" fill="{accent[0]}">{idx}</text>'
            + (f'<rect x="{w-84}" y="22" width="60" height="22" rx="11" fill="#0d2a2f" stroke="#2dd4bf" stroke-opacity=".7"/>'
               f'<circle class="pl" cx="{w-70}" cy="33" r="3.5" fill="#2dd4bf"/>'
               f'<text class="m" x="{w-62}" y="37" font-size="11" letter-spacing="2" fill="#7ff5e4">LIVE</text>' if live else
               f'<circle class="pl" cx="{w-30}" cy="34" r="4" fill="{accent[-1]}"/>') +
            f'<text x="24" y="70" font-size="25" font-weight="700" fill="#f1f5ff">{escape(title)}</text>'
            f'<rect x="24" y="80" width="46" height="2" rx="1" fill="url(#g)"/>'
            f'<text x="24" y="104" font-size="13.5" fill="#9fb0d8">{d}</text>{pills}')
    return save(name, svg(w, h, body, css, defs))


def about():
    w, h = 830, 330
    rows = [
        ("$ whoami", [("Ardial. Software engineer, ex machine operator, full-time curious :D", "#e8eeff")]),
        ("$ cat languages.txt", [("Indonesian, English, Korean (basic), German A2, and too many programming ones wkwkwk", C1)]),
        ("$ cat fun_fact.txt", [("equal is not always equal in JS :'", C2)]),
        ("$ ./status --now", [("building a game, a CRM and a degree. at the same time.", C3)]),
    ]
    T, cw = 20, 9.0
    css = ("@keyframes bl{0%,49%{opacity:1}50%,100%{opacity:0}}.bl{animation:bl 1.1s steps(1) infinite}")
    body, defs = "", lin("g") + GRID + GLOW
    y = 92
    n = len(rows)
    step = T * 0.92 / n
    for i, (cmd, outs) in enumerate(rows):
        s, e = i * step, i * step + 1.6
        o = e + 0.3
        pc = lambda v: v / T * 100
        r = 97
        css += (f"@keyframes a{i}{{0%,{pc(s):.2f}%{{transform:scaleX(0)}}{pc(e):.2f}%,{r}%{{transform:scaleX(1)}}100%{{transform:scaleX(0)}}}}"
                f"@keyframes b{i}{{0%,{pc(o):.2f}%{{opacity:0}}{pc(o+.5):.2f}%,{r}%{{opacity:1}}100%{{opacity:0}}}}"
                f"@keyframes c{i}{{0%,{pc(s):.2f}%{{opacity:0;transform:translateX(0)}}{pc(s+.01):.2f}%{{opacity:1}}"
                f"{pc(e):.2f}%{{opacity:1;transform:translateX({len(cmd)*cw}px)}}{pc(o+.3):.2f}%,100%{{opacity:0;transform:translateX({len(cmd)*cw}px)}}}}"
                f".a{i}{{animation:a{i} {T}s linear infinite;transform-box:fill-box;transform-origin:left center}}"
                f".b{i}{{animation:b{i} {T}s linear infinite}}.c{i}{{animation:c{i} {T}s linear infinite}}")
        defs += f'<clipPath id="k{i}"><rect class="a{i}" x="30" y="{y-18}" width="{len(cmd)*cw+4}" height="26"/></clipPath>'
        body += (f'<g clip-path="url(#k{i})"><text class="m" x="30" y="{y}" font-size="15" textLength="{len(cmd)*cw}" fill="{C1}">'
                 f'<tspan fill="{C3}">$</tspan>{escape(cmd[1:])}</text></g>'
                 f'<rect class="c{i}" x="31" y="{y-14}" width="8" height="18" fill="{C1}" opacity="0"/>')
        oy = y
        for txt, col in outs:
            oy += 22
            body += f'<text class="m b{i}" x="46" y="{oy}" font-size="14" fill="{col}" opacity="0">{escape(txt)}</text>'
        y = oy + 26
    css += "@media (prefers-reduced-motion: reduce){.b0,.b1,.b2,.b3{opacity:1}.c0,.c1,.c2,.c3{display:none}}"
    body += f'<text class="m" x="30" y="{y}" font-size="15" fill="{C3}">$</text><rect class="bl" x="46" y="{y-14}" width="8" height="18" fill="{C1}"/>'
    dots = "".join(f'<circle cx="{28+i*22}" cy="24" r="6" fill="{c}"/>' for i, c in enumerate(("#ff5f57", "#febc2e", "#28c840")))
    frame = (f'{panel(w, h, 16)}<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="16" fill="none" stroke="#2a3360"/>'
             f'<rect width="{w}" height="48" rx="16" fill="#0f1430"/><rect y="30" width="{w}" height="18" fill="#0f1430"/>'
             f'<rect y="48" width="{w}" height="1.5" fill="url(#g)" opacity=".7"/>{dots}'
             f'<text class="m" x="{w/2}" y="29" font-size="12" text-anchor="middle" fill="#6b7aa8" letter-spacing="1">ardial@dev: ~</text>')
    return save("about.svg", svg(w, h, frame + body, css, defs))


def divider():
    w, h = 830, 14
    css = "@keyframes mv{0%{transform:translateX(-160px)}100%{transform:translateX(830px)}}.mv{animation:mv 5s ease-in-out infinite}"
    defs = lin("g") + '<linearGradient id="p" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>' + GLOW
    body = (f'<rect width="{w}" height="{h}" rx="7" fill="{BG}"/><rect x="12" y="6" width="{w-24}" height="2" rx="1" fill="#1d2547"/>'
            f'<g clip-path="url(#c)"><rect class="mv" x="0" y="6" width="160" height="2" fill="url(#g)"/>'
            f'<rect class="mv" x="40" y="5" width="80" height="4" fill="url(#p)" filter="url(#glow)"/></g>')
    defs += '<clipPath id="c"><rect x="12" y="0" width="806" height="14"/></clipPath>'
    return save("divider.svg", svg(w, h, body, css, defs))


def journey():
    w = 830
    items = [
        ("2015-18", "SMK Bandung. 5th place West Java MikroTik Olympiad, led the student council"),
        ("2017", "IT support intern. Fixed printers, felt like a hacker wkwkwk"),
        ("2019", "network engineer + literally climbing telecom towers"),
        ("2020-25", "machine operator in Korea, 12h shifts. Coded at night :'"),
        ("2023", "Radix blockchain freelance, $5k grant :D"),
        ("2025", "bootcamp 100/100 in 2 months, then mentored 200+ students"),
        ("2025-26", "blockchain eng: Rust\u2192WASM 50% faster, storage -90%"),
        ("2026", "Polaris Web + rebuilding Siveta + studying math. sleep? never heard of her"),
    ]
    n, row, top, T = len(items), 52, 36, 18
    h = top * 2 + (n - 1) * row
    cols = [C1, C1, C2, C2, C3, C3, C2, C1]
    pc = lambda v: v / T * 100
    css = "@keyframes bl{0%,49%{opacity:1}50%,100%{opacity:0}}"
    defs = lin("g", (C1, C2, C3), 0, 1) + GRID + GLOW
    body = panel(w, h, 16)
    x = 150
    for i, (yr, cap) in enumerate(items):
        y = top + i * row
        s0 = 0.8 + i * 1.7
        css += (f"@keyframes n{i}{{0%,{pc(s0):.2f}%{{opacity:.12}}{pc(s0+.6):.2f}%,95%{{opacity:1}}100%{{opacity:.12}}}}"
                f"@keyframes l{i}{{0%,{pc(s0):.2f}%{{stroke-dashoffset:1}}{pc(s0+1.1):.2f}%,95%{{stroke-dashoffset:0}}100%{{stroke-dashoffset:1}}}}"
                f".n{i}{{animation:n{i} {T}s ease-in-out infinite}}.l{i}{{animation:l{i} {T}s ease-in-out infinite}}")
        if i:
            yp = y - row
            body += (f'<line x1="{x}" y1="{yp}" x2="{x}" y2="{y}" stroke="#1d2547" stroke-width="2"/>'
                     f'<line class="l{i}" x1="{x}" y1="{yp}" x2="{x}" y2="{y}" stroke="url(#g)" stroke-width="3" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" filter="url(#glow)"/>'
                     f'<line class="l{i}" x1="{x}" y1="{yp}" x2="{x}" y2="{y}" stroke="url(#g)" stroke-width="2" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>')
        body += (f'<circle cx="{x}" cy="{y}" r="7" fill="{BG}" stroke="#2a3360" stroke-width="2"/>'
                 f'<g class="n{i}"><circle cx="{x}" cy="{y}" r="11" fill="{cols[i]}" filter="url(#glow)" opacity=".7"/>'
                 f'<circle cx="{x}" cy="{y}" r="6" fill="{cols[i]}"/>'
                 f'<text class="m" x="{x-24}" y="{y+5}" font-size="15" font-weight="700" text-anchor="end" fill="{cols[i]}">{yr}</text>'
                 f'<text x="{x+26}" y="{y+5}" font-size="15.5" fill="#dbe7ff">{escape(cap)}</text></g>')
    css += "@media (prefers-reduced-motion: reduce){[class^=n]{opacity:1}}"
    return save("journey.svg", svg(w, h, body, css, defs))


def readme(P):
    import re
    cards = [("simpul", "Simpul", "simpul-monorepo"), ("mnemo", "Mnemo", "mnemo"), ("treecord", "Treecord", "treecord-frontend"), ("qswap", "QSwap", "Qswap"),
             ("jack", "Jack toolchain", "JackCompiler"), ("plugins", "Claude Code plugins: pspt and q-motion", "pspt"), ("novamail", "NovaMail", "NovaMail"), ("xeno-swarm", "Xeno Swarm: Last Light", "xeno-swarm")]
    grid = '<p align="center">\n' + "\n".join(f'  <a href="https://github.com/meQlause/{r}"><img src="assets/card-{f}.svg" width="49%" alt="{a}" /></a>' for f, a, r in cards) + "\n</p>\n"
    bg, t, ic, tx = "0b0f1a", "22d3ee", "8b5cf6", "c9d4f5"
    col = f"bg_color={bg}&title_color={t}&icon_color={ic}&text_color={tx}&hide_border=true"
    dv = '<img src="assets/divider.svg" width="100%" alt="" />'
    hd = lambda n, a: f'<img src="assets/h-{n}.svg" width="100%" alt="{a}" />'
    sk = lambda ids, a: f'  <img src="https://skillicons.dev/icons?i={ids}&theme=dark" alt="{a}" />'
    r = f'''<div align="center">

<img src="assets/header.svg" width="100%" alt="ARDIAL - Software Engineer" />

<p>
  <a href="https://ardial.my.id"><img src="https://img.shields.io/badge/WEBSITE-ardial.my.id-0b0f1a?style=for-the-badge&labelColor=0b0f1a&color=22d3ee" alt="Website" /></a>
  <a href="https://www.linkedin.com/in/ardial"><img src="https://img.shields.io/badge/LINKEDIN-in%2Fardial-0b0f1a?style=for-the-badge&labelColor=0b0f1a&color=8b5cf6" alt="LinkedIn" /></a>
  <a href="mailto:contact@ardial.my.id"><img src="https://img.shields.io/badge/EMAIL-contact%40ardial.my.id-0b0f1a?style=for-the-badge&labelColor=0b0f1a&color=ec4899" alt="Email" /></a>
</p>

hi, I'm Ardial :D I used to run a factory machine in South Korea 12 hours a day, 6 days a week, and wrote blockchain code at night.<br />
Plot twist: now it's my actual job wkwkwk. T-shaped engineer: design, build, deploy, then run it in prod.<br />
Currently at PT. Polaris Web, also studying math at Universitas Terbuka. Yes, I sleep sometimes.

{dv}

{hd("journey", "Journey")}

<img src="assets/journey.svg" width="100%" alt="Timeline from IT support intern in 2017 to software developer in 2026" />

{dv}

{hd("projects", "Projects")}

{grid}
{dv}

{hd("stack", "Stack")}

<p>
{sk("ts,js,react,nextjs,tailwind", "Frontend")}<br />
{sk("nodejs,nestjs,go,laravel,python,fastapi", "Backend")}<br />
{sk("rust,solidity,cs,unity,blender", "Systems, chain and game")}<br />
{sk("docker,kubernetes,aws,gcp,azure,githubactions,linux,debian", "Infra")}<br />
{sk("postgres,mysql,mongodb,redis", "Data")}
</p>

{dv}

{hd("stats", "Stats")}

<p>
  <img height="165" src="https://github-readme-stats.vercel.app/api?username=meQlause&show_icons=true&count_private=true&include_all_commits=true&{col}" alt="GitHub stats" />
  <img height="165" src="https://github-readme-stats.vercel.app/api/top-langs/?username=meQlause&exclude_repo=KNN-Image-Classification&layout=compact&langs_count=8&{col}" alt="Top languages" />
</p>
<p>
  <img src="https://streak-stats.demolab.com?user=meQlause&background={bg}&ring={ic}&fire=ec4899&currStreakLabel={t}&sideLabels={t}&currStreakNum={tx}&sideNums={tx}&dates=6b7aa8&stroke=252d52&hide_border=true" alt="GitHub streak" />
</p>
<p>
  <img src="https://github-readme-activity-graph.vercel.app/graph?username=meQlause&bg_color={bg}&color={t}&line={ic}&point=ec4899&area=true&area_color={ic}&hide_border=true" width="100%" alt="Contribution activity" />
</p>

{dv}

{hd("about", "About")}

<img src="assets/about.svg" width="100%" alt="Terminal: whoami, languages, fun fact, status" />

{dv}

thanks for dropping by, jangan lupa star ya :D

</div>
'''
    base = os.path.dirname(OUT)
    open(os.path.join(base, "README.md"), "w", encoding="utf-8").write(r)
    h = '<!doctype html><meta charset=utf-8><body style="margin:0;background:#0d1117;color:#c9d1d9;font:16px sans-serif"><div style="width:830px;margin:20px auto;text-align:center">'
    b = re.sub(r"<img [^>]*src=\"https://[^>]*>", "", r.replace('<div align="center">', "<div>"))
    b = b.replace("<p>", "<p>").replace('<p align="center">', "<p>")
    open(os.path.join(base, "preview.html"), "w", encoding="utf-8").write(h + b + "</div>")


if __name__ == "__main__":
    sizes = {}
    sizes["header.svg"] = save("header.svg", header())
    for n, t, g in [("journey", "JOURNEY", "01 / story"), ("projects", "PROJECTS", "02 / build"), ("stack", "STACK", "03 / tools"), ("stats", "STATS", "04 / numbers"), ("about", "ABOUT", "05 / shell")]:
        heading(f"h-{n}.svg", t, g)
    P = [
        ("card-simpul.svg", "01", "Simpul", "AI routes busy group-chat messages to the right role or backup, on their phone.", ["Express", "TS", "PostgreSQL", "Gemini", "React"], (C1, C2), True),
        ("card-mnemo.svg", "02", "Mnemo", "AI note-taking with RAG chat that cites your own notes, plus pgvector search.", ["FastAPI", "LangChain", "Gemini", "React"], (C2, C3), True),
        ("card-treecord.svg", "03", "Treecord", "Pays tree planters only for trees that survive: 6 GPS-signed check-ins over 36 months.", ["Solidity", "TypeScript", "React", "Base"], (C3, C2)),
        ("card-qswap.svg", "04", "QSwap", "DeFi swaps, smart order routing and liquidity pools. Uniswap V2 x*y=k on Radix and Ethereum.", ["Radix", "Ethereum", "DeFi"], (C1, C3), True),
        ("card-jack.svg", "05", "Jack toolchain", "Assembler, VM translator and Jack compiler, all from scratch in Rust.", ["Rust"], (C3, C1)),
        ("card-plugins.svg", "06", "Claude Code plugins", "pspt: requirements + HTML mockup in, full spec set out. q-motion: markdown spec in, rendered MP4 out.", ["pspt", "q-motion", "JavaScript"], (C2, C1)),
        ("card-novamail.svg", "07", "NovaMail", "Self-hosted email service: SMTP server, IMAP, auth and a working webmail.", ["TypeScript"], (C1, C2)),
        ("card-xeno-swarm.svg", "08", "Xeno Swarm: Last Light", "Twin-stick alien survival shooter for Android. In development.", ["Unity 6", "C#"], (C2, C3)),
    ]
    for p in P:
        card(*p)
    journey()
    about()
    divider()
    for f in sorted(os.listdir(OUT)):
        print(f, os.path.getsize(os.path.join(OUT, f)))
    readme(P)
