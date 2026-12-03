"""Generate animated SVGs for the GitHub profile README (light + dark)."""
import base64, io, os, textwrap, sys
from pathlib import Path
from fontTools import subset
from fontTools.ttLib import TTFont

FONTS = Path(os.environ.get("FONTS_DIR", "/home/claude/fonts"))
OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "/home/claude/profile/assets")
OUT.mkdir(parents=True, exist_ok=True)

FACES = {
    "disp": next(FONTS.glob("*fraunces*/package/files")) / "fraunces-latin-600-normal.woff2",
    "serif": next(FONTS.glob("*fraunces*/package/files")) / "fraunces-latin-400-normal.woff2",
    "mono": next(FONTS.glob("*jetbrains*/package/files")) / "jetbrains-mono-latin-400-normal.woff2",
}
FAMILY = {"disp": ("Fr", 600), "serif": ("Fr", 400), "mono": ("JB", 400)}

THEMES = {
    "light": dict(bg="#0C0B0A", ink="#F2EDE4", muted="#A39B8E", line="#2A2621", accent="#FF6A3D", soft="#171512"),
    "dark": dict(bg="#0C0B0A", ink="#F2EDE4", muted="#A39B8E", line="#2A2621", accent="#FF6A3D", soft="#171512"),
}


def font_css(texts):
    """Embed only the glyphs each face actually draws."""
    css = []
    for key, chars in texts.items():
        if not chars:
            continue
        path = next(FACES[key].parent.glob(FACES[key].name)) if not FACES[key].exists() else FACES[key]
        f = TTFont(path)
        opts = subset.Options(); opts.flavor = "woff2"; opts.layout_features = ["kern", "liga"]
        s = subset.Subsetter(opts); s.populate(text="".join(sorted(set(chars)))); s.subset(f)
        buf = io.BytesIO(); f.flavor = "woff2"; f.save(buf)
        fam, w = FAMILY[key]
        css.append(f"@font-face{{font-family:{fam}{key};font-weight:{w};src:url(data:font/woff2;base64,{base64.b64encode(buf.getvalue()).decode()}) format('woff2')}}")
    return "".join(css)


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


REDUCE = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"

# ---------------------------------------------------------------- header
PHRASES = [
    "I build AI agents that check other agents’ work.",
    "RAG pipelines, but every answer brings receipts.",
    "Currently teaching LLMs to say “I don’t know.”",
    "Based in Pune. Runs mostly on chai.",
]
CW = 12  # JetBrains Mono advance at 20px = 0.6em


def header(t):
    W, H, slot = 880, 250, 5
    total = slot * len(PHRASES)
    name = "Hey, I’m Shri."
    groups, kf = [], []
    for i, p in enumerate(PHRASES):
        n = len(p); w = n * CW
        groups.append(f"""
  <g class="p p{i}" clip-path="url(#card)">
    <text class="mono" x="78" y="196">{esc(p)}</text>
    <rect class="cover c{i}" x="78" y="176" width="{w + 16}" height="28" fill="{t['bg']}"/>
    <rect class="cur c{i}" x="78" y="179" width="11" height="22" fill="{t['accent']}"/>
  </g>""")
        type_end = 1.8 / total * 100
        hold_end = (slot - 0.5) / total * 100
        out = slot / total * 100
        kf.append(f"""
.p{i}{{opacity:0;animation:show{i} {total}s infinite;}}
.c{i}{{animation:type{i} {total}s steps({n}) infinite;}}
@keyframes show{i}{{0%,{i*slot/total*100:.3f}%{{opacity:0}}{i*slot/total*100+0.01:.3f}%,{i*slot/total*100+hold_end:.3f}%{{opacity:1}}{i*slot/total*100+out:.3f}%,100%{{opacity:0}}}}
@keyframes type{i}{{0%,{i*slot/total*100:.3f}%{{transform:translateX(0)}}{i*slot/total*100+type_end:.3f}%,100%{{transform:translateX({w}px)}}}}""")
    fonts = font_css({"disp": name, "mono": "".join(PHRASES) + ">"})
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Hey, I’m Shri. I build AI agents and RAG pipelines in Pune.">
<style>{fonts}
.disp{{font:600 76px Frdisp,Georgia,serif;fill:{t['ink']};letter-spacing:-0.02em}}
.mono{{font:400 20px JBmono,ui-monospace,Menlo,monospace;fill:{t['muted']}}}
.prompt{{font:400 20px JBmono,ui-monospace,Menlo,monospace;fill:{t['accent']}}}
.u{{stroke-dasharray:200;stroke-dashoffset:200;animation:draw 1.1s cubic-bezier(.16,1,.3,1) .5s forwards}}
@keyframes draw{{to{{stroke-dashoffset:0}}}}
{''.join(kf)}
.cur{{opacity:.9}}
{REDUCE}
@media (prefers-reduced-motion:reduce){{.u{{stroke-dashoffset:0}}.p0{{opacity:1}}.c0.cover{{transform:translateX(600px)}}}}
</style>
<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="18" fill="{t['bg']}" stroke="{t['line']}"/>
<clipPath id="card"><rect x="1" y="1" width="{W-2}" height="{H-2}" rx="18"/></clipPath>
<text class="disp" x="48" y="122">{esc(name)}</text>
<path class="u" d="M372 142 C 410 132, 450 150, 490 140 S 530 136, 552 132" fill="none" stroke="{t['accent']}" stroke-width="6" stroke-linecap="round"/>
<text class="prompt" x="48" y="196">&gt;</text>
{''.join(groups)}
</svg>"""


# ---------------------------------------------------------------- cards
def motif(kind, t):
    a, m, l = t["accent"], t["muted"], t["line"]
    if kind == "radar":
        return f"""<g transform="translate(340 125)">
  <circle r="70" fill="none" stroke="{l}" stroke-width="1.5"/><circle r="46" fill="none" stroke="{l}" stroke-width="1.5"/><circle r="22" fill="none" stroke="{l}" stroke-width="1.5"/>
  <path d="M0 -76 V76 M-76 0 H76" stroke="{l}" stroke-width="1"/>
  <g class="spin"><path d="M0 0 L0 -70 A70 70 0 0 1 49.5 -49.5 Z" fill="{a}" opacity=".22"/><path d="M0 0 L0 -70" stroke="{a}" stroke-width="2"/></g>
  <circle class="blip b1" cx="30" cy="-38" r="5" fill="{a}"/><circle class="blip b2" cx="-44" cy="20" r="5" fill="{a}"/><circle class="blip b3" cx="18" cy="48" r="5" fill="{a}"/>
</g>"""
    if kind == "cite":
        rows = []
        for i, w in enumerate([96, 80, 108]):
            y = 68 + i * 40
            rows.append(f'<rect x="268" y="{y}" width="{w}" height="8" rx="4" fill="{l}"/><rect x="268" y="{y+14}" width="{w-30}" height="8" rx="4" fill="{l}"/>'
                        f'<g class="pop q{i}"><rect x="{276+w}" y="{y-4}" width="34" height="26" rx="6" fill="none" stroke="{a}" stroke-width="2"/>'
                        f'<text class="cm" x="{293+w}" y="{y+14}" text-anchor="middle">{i+1}</text></g>')
        return "".join(rows)
    if kind == "pipe":
        return f"""<path id="pp" d="M268 170 C 300 170, 300 80, 340 80 S 380 170, 416 170" fill="none" stroke="{l}" stroke-width="2"/>
<circle cx="268" cy="170" r="12" fill="{t['bg']}" stroke="{m}" stroke-width="2"/><circle cx="340" cy="80" r="12" fill="{t['bg']}" stroke="{m}" stroke-width="2"/><circle cx="416" cy="170" r="14" fill="{a}"/>
<circle r="5" fill="{a}"><animateMotion dur="2.6s" repeatCount="indefinite" keyPoints="0;1" keyTimes="0;1" calcMode="spline" keySplines=".45 0 .2 1"><mpath href="#pp"/></animateMotion></circle>"""
    if kind == "bars":
        bars = []
        for i, h in enumerate([60, 96, 44, 120, 78]):
            bars.append(f'<rect class="bar r{i}" x="{270 + i*30}" y="{190-h}" width="18" height="{h}" rx="3" fill="{a if i == 3 else m}" opacity="{1 if i == 3 else .45}"/>')
        return f'<path d="M262 191 H418" stroke="{l}" stroke-width="2"/>' + "".join(bars)
    if kind == "scan":
        cells = []
        hot = {(1, 2), (2, 2), (3, 1)}
        for r in range(4):
            for c in range(4):
                x, y = 274 + c * 36, 62 + r * 36
                if (r, c) in hot:
                    cells.append(f'<rect class="hot h{r}{c}" x="{x}" y="{y}" width="30" height="30" rx="4" fill="{a}"/>')
                else:
                    cells.append(f'<rect x="{x}" y="{y}" width="30" height="30" rx="4" fill="{l}"/>')
        return "".join(cells) + f'<rect class="sweep" x="268" y="58" width="150" height="3" rx="1.5" fill="{a}"/>'
    if kind == "chat":
        return f"""<g transform="translate(16 0)"><g class="pop q0"><rect x="290" y="58" width="116" height="30" rx="15" fill="{l}"/><rect x="304" y="70" width="70" height="6" rx="3" fill="{m}"/></g>
<g class="pop q1"><rect x="262" y="100" width="26" height="32" rx="4" fill="none" stroke="{m}" stroke-width="2"/><rect x="296" y="100" width="26" height="32" rx="4" fill="none" stroke="{a}" stroke-width="2"/><rect x="330" y="100" width="26" height="32" rx="4" fill="none" stroke="{l}" stroke-width="2"/><path d="M337 112 h12 v10 h-12 Z M339 112 v-3 a4 4 0 0 1 8 0 v3" fill="none" stroke="{m}" stroke-width="1.5"/></g>
<g class="pop q2"><rect x="262" y="146" width="132" height="44" rx="14" fill="{a}"/><rect x="276" y="158" width="88" height="6" rx="3" fill="{t['bg']}" opacity=".85"/><rect x="276" y="172" width="54" height="6" rx="3" fill="{t['bg']}" opacity=".85"/></g></g>"""
    return ""


MOTIF_CSS = """
.spin{animation:spin 4s linear infinite;transform-origin:0 0}
@keyframes spin{to{transform:rotate(360deg)}}
.blip{opacity:0;animation:blip 4s infinite}.b1{animation-delay:.5s}.b2{animation-delay:2.4s}.b3{animation-delay:3.3s}
@keyframes blip{0%{opacity:0}5%{opacity:1}40%{opacity:0}100%{opacity:0}}
.pop{opacity:0;animation:pop 6s cubic-bezier(.16,1,.3,1) infinite}.q1{animation-delay:.6s}.q2{animation-delay:1.2s}
@keyframes pop{0%{opacity:0;transform:translateY(6px)}8%,80%{opacity:1;transform:none}92%,100%{opacity:0}}
.bar{transform-box:fill-box;transform-origin:50% 100%;animation:breathe 3.2s ease-in-out infinite alternate}
.r1{animation-delay:-.6s}.r2{animation-delay:-1.4s}.r3{animation-delay:-2s}.r4{animation-delay:-.9s}
.sweep{animation:sweep 3.6s cubic-bezier(.45,0,.2,1) infinite}
@keyframes sweep{from{transform:translateY(0)}to{transform:translateY(140px)}}
.hot{opacity:.15;animation:hot 3.6s infinite}.h12{animation-delay:.9s}.h22{animation-delay:1.7s}.h31{animation-delay:2.5s}
@keyframes hot{0%{opacity:.15}4%,70%{opacity:1}100%{opacity:.15}}
@keyframes breathe{from{transform:scaleY(.55)}to{transform:scaleY(1)}}
"""


def card(title, blurb, stack, kind, t, tag=None):
    W, H = 440, 250
    tl = textwrap.wrap(title, 17)
    bl = textwrap.wrap(blurb, 30)
    y0 = 58
    ttl = "".join(f'<text class="t" x="28" y="{y0 + i*32}">{esc(s)}</text>' for i, s in enumerate(tl))
    by = y0 + len(tl) * 32 + 8
    bl_svg = "".join(f'<text class="b" x="28" y="{by + i*22}">{esc(s)}</text>' for i, s in enumerate(bl))
    tag_svg = ""
    if tag:
        tag_svg = f'<circle cx="{W-62}" cy="30" r="4" fill="{t["accent"]}"><animate attributeName="opacity" values="1;.25;1" dur="1.6s" repeatCount="indefinite"/></circle><text class="s" x="{W-52}" y="34" fill="{t["accent"]}">{esc(tag)}</text>'
    fonts = font_css({"disp": title, "serif": blurb, "mono": stack + "123" + (tag or "")})
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{esc(title)}: {esc(blurb)}">
<style>{fonts}
.t{{font:600 27px Frdisp,Georgia,serif;fill:{t['ink']};letter-spacing:-0.01em}}
.b{{font:400 16px Frserif,Georgia,serif;fill:{t['muted']}}}
.s{{font:400 12.5px JBmono,ui-monospace,Menlo,monospace;fill:{t['muted']}}}
.cm{{font:400 14px JBmono,ui-monospace,Menlo,monospace;fill:{t['accent']}}}
{MOTIF_CSS}{REDUCE}
</style>
<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="16" fill="{t['bg']}" stroke="{t['line']}"/>
{ttl}{bl_svg}{tag_svg}
<text class="s" x="28" y="{H-26}">{esc(stack)}</text>
{motif(kind, t)}
</svg>"""


CARDS = {
    "drone": ("Drone Security Analyst Agent", "Watches drone footage all night and flags loiterers and late-night visitors.", "LangGraph · Llama 4 · pgvector · React", "radar", None),
    "groundtruth": ("GroundTruth AI", "A research buddy that reads arXiv so you don’t have to, and cites every single claim.", "LangGraph · Milvus · Docling · FastAPI", "cite", None),
    "cerebrus": ("Cerebrus", "Ask your company’s docs anything in Telegram. It only answers from files you’re allowed to open.", "LangGraph · pgvector · LiteLLM · Docker", "chat", "live"),
    "opm": ("Ocean Pollutant Monitor", "Looks at satellite shots of the sea and finds the plastic floating in it.", "U-Net · scikit-learn · Sentinel-2", "scan", None),
}

if __name__ == "__main__":
    for name, t in THEMES.items():
        (OUT / f"header-{name}.svg").write_text(header(t))
        for key, (title, blurb, stack, kind, tag) in CARDS.items():
            (OUT / f"{key}-{name}.svg").write_text(card(title, blurb, stack, kind, t, tag))
    for p in sorted(OUT.glob("*.svg")):
        print(p.name, p.stat().st_size)
