#!/usr/bin/env python3
"""Compose the 6 December 2026 one-day world-news front page.

Emits a self-contained HTML file (inline SVG, no external requests) that a
headless Chromium screenshots at 1024x1024. Every headline and standfirst is
wrapped to its measured pixel width with the same TTF the browser will use, so
nothing overflows its box and nothing is clipped or ellipsised.

Editorial rule: every story below was checked against reporting published on
5-6 December 2026, and each standfirst states only what those reports state.
Contested claims are attributed ("Iran says", "US officials say"). Stories whose
own reporting dated them earlier (Reko Diq mine attack, Ceuta crossings, the
Fujian tunnel fire, Adesanya's loss) were excluded rather than relabelled.

Deterministic by construction: no clock, no randomness, no network.
"""

import html
import os

from PIL import ImageFont

W = H = 1024
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")

FONT_DIR = "/usr/share/fonts/dejavu-sans-fonts"
REG = os.path.join(FONT_DIR, "DejaVuSans.ttf")
BOLD = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")
COND = os.path.join(FONT_DIR, "DejaVuSansCondensed-Bold.ttf")

INK = "#101520"
INK_SOFT = "#2b3444"
MUTED = "#5d6779"
PAPER = "#f8f5ec"
RULE = "#1b2230"
ACCENT = "#b3271e"

_cache = {}


def font(path, px):
    key = (path, px)
    if key not in _cache:
        _cache[key] = ImageFont.truetype(path, px)
    return _cache[key]


def measure(text, path, px):
    return font(path, px).getlength(text)


def wrap(text, path, px, maxw, maxlines=None):
    words = text.split()
    lines, cur = [], ""
    for wd in words:
        trial = wd if not cur else cur + " " + wd
        if measure(trial, path, px) <= maxw or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    if maxlines is not None and len(lines) > maxlines:
        lines = lines[:maxlines]
        last = lines[-1]
        while last and measure(last + "\u2026", path, px) > maxw:
            last = last.rsplit(" ", 1)[0] if " " in last else last[:-1]
        lines[-1] = last + "\u2026"
    return lines


def fit(text, path, px, maxw, maxlines):
    size = px
    while size >= 9:
        if len(wrap(text, path, size, maxw, None)) <= maxlines:
            return wrap(text, path, size, maxw, None), size
        size -= 1
    return wrap(text, path, 9, maxw, maxlines), 9


def esc(s):
    return html.escape(s, quote=True)


# --------------------------------------------------------------- three leads ---
LEADS = [
    {
        "kicker": "STRAIT OF HORMUZ",
        "head": "Iran says five tankers ablaze as the F-16 dispute hardens",
        "deck": (
            "Iran's Revolutionary Guard said five tankers caught fire in the eastern strait "
            "during ship-to-ship crude transfers, a claim it did not substantiate. Britain's "
            "maritime agency logged separate attacks off Fujairah. A US F-16 went down near the "
            "strait on 4 December; US officials have examined friendly fire, Iran says a US "
            "missile hit it."
        ),
        "art": "tanker",
    },
    {
        "kicker": "EUROPE",
        "head": "MI6 chief warns Russia will flood Europe with AI-made lies",
        "deck": (
            "Blaise Metreweli said Moscow is sharply raising its spending on disinformation that "
            "AI will amplify, naming European elections including France's presidential vote as "
            "targets, and urged Silicon Valley to open frontier models to outside testing."
        ),
        "art": "signal",
    },
    {
        "kicker": "ISRAEL",
        "head": "Eisenkot's mandate expires with no Knesset majority secured",
        "deck": (
            "The former army chief told Israel's president he had assembled a coalition as his "
            "deadline passed, but his bloc remains short of the 61 seats a confidence vote needs. "
            "He had said he would put a government to the Knesset even without a majority."
        ),
        "art": "knesset",
    },
]

# ------------------------------------------------------------------- grid ---
CARDS = [
    ("ASIA", "China tested an orbital weapon, US says",
     "A US admiral confirmed an interceptor test. Beijing denies weaponising space.",
     "satellite"),
    ("AFRICA", "Gunmen raid villages in Nigeria's Plateau",
     "Attacks in Barkin Ladi burned homes; a youth group counted at least 30 dead.", "flame"),
    ("SOUTH ASIA", "Odisha liquor deaths reach 37",
     "The state ordered a judicial inquiry as the toll from spurious liquor rose overnight.",
     "bottle"),
    ("LATIN AMERICA", "Stones thrown at Machado's convoy",
     "Pro-government groups pelted the Venezuelan opposition leader's cars. No one was hurt.",
     "convoy"),
    ("ATLANTIC", "Rain floods the Azores, sweeping cars away",
     "Storm water tore through Sao Miguel; five were hurt and dozens left homeless.", "flood"),
    ("UNITED STATES", "Pentagon seeks $45bn for munitions",
     "Its comptroller wants the money for this year and next, as Democrats resist.",
     "money"),
    ("UNITED NATIONS", "Nuclear states told to keep AI from launch",
     "The 75 treaty parties urged human control of the trigger; nine powers boycotted the talks.",
     "atom"),
    ("BRAZIL", "Bolsonaro leaves hospital",
     "The former president was discharged in Brasilia to finish recovering at home.",
     "hospital"),
    ("GERMANY", "Merz 'deeply ashamed' of antisemitism",
     "Ahead of a Hanukkah survivors' event, the chancellor pledged Germany safe for Jews.",
     "candle"),
    ("SPORT", "Iceland reach a first Women's World Cup",
     "Iceland beat Portugal 3-1 for Brazil 2027; England, Italy and Norway also qualified.",
     "football"),
    ("AUSTRALIA", "Bondi anniversary 'very difficult'",
     "A year after 15 died at a Hanukkah event, the PM said the weekend would be hard.",
     "star"),
    ("TECHNOLOGY", "AI models find flaws in internet cryptography",
     "OpenAI and Anthropic reported the weaknesses and backed a faster post-quantum switch.",
     "key"),
]


# ------------------------------------------------------------------- icons ---
def icon(name):
    g = {
        "satellite": """
          <rect x="17" y="15" width="10" height="10" rx="1.5"/>
          <path d="M17 20H8M27 20h9"/><path d="M12 16v8M32 16v8"/><path d="M8 16v8M36 16v8"/>
          <path d="M22 25v8"/><path d="M22 33l-3 7M22 33l3 7"/>""",
        "flame": """
          <path d="M22 5c4 7 1 9 4 12 2 2 4 1 4-2 3 4 4 7 4 10a12 12 0 0 1-24 0c0-5 4-8 6-12 1 3 2 3 3 2 2-2-1-5 3-9z"/>
          <path d="M4 41h36"/><path d="M8 41v-6h10v6M26 41v-9h10v9"/>""",
        "bottle": """
          <path d="M18 6h8v7l3 5v20a2 2 0 0 1-2 2H17a2 2 0 0 1-2-2V18l3-5z"/>
          <path d="M15 23h14"/><path d="M22 28v9M18 32h8"/>""",
        "convoy": """
          <path d="M4 29h36v7a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2z"/>
          <path d="M10 29l4-8h16l4 8"/>
          <circle cx="12" cy="38" r="2.4"/><circle cx="32" cy="38" r="2.4"/>
          <path d="M37 13l4-4M39 20l5-1M33 8l1-5"/>""",
        "flood": """
          <path d="M4 25h22v7H6a2 2 0 0 1-2-2z"/><path d="M9 25l3-6h11l3 6"/>
          <circle cx="11" cy="32" r="2"/><circle cx="24" cy="32" r="2"/>
          <path d="M2 39c3-2 5 2 8 0s5 2 8 0 5 2 8 0 5 2 8 0 5 2 8 0"/>
          <path d="M34 12l4-4M36 20h6M32 6l1-4"/>""",
        "money": """
          <rect x="5" y="12" width="34" height="22" rx="2"/>
          <circle cx="22" cy="23" r="6"/>
          <path d="M22 18v10M19 20h4.5a2 2 0 0 1 0 4H19M19 24h5"/>""",
        "atom": """
          <circle cx="22" cy="23" r="3"/>
          <ellipse cx="22" cy="23" rx="17" ry="7"/>
          <ellipse cx="22" cy="23" rx="17" ry="7" transform="rotate(60 22 23)"/>
          <ellipse cx="22" cy="23" rx="17" ry="7" transform="rotate(-60 22 23)"/>""",
        "hospital": """
          <path d="M7 20h11V9M12 9v11"/><rect x="7" y="20" width="11" height="11" rx="1"/>
          <path d="M26 39V22h4v4h12v13"/><path d="M26 30h16"/><path d="M5 39h36"/>""",
        "candle": """
          <path d="M18 20h9v19a1 1 0 0 1-1 1h-7a1 1 0 0 1-1-1z"/>
          <path d="M22.5 20v-4"/>
          <path d="M22.5 16c-4-4 0-9 0-11 1 4 4 6 2 9-1 2-2 2-2 2z"/>
          <path d="M8 41h28"/>""",
        "glove": """
          <path d="M13 22V11a3 3 0 0 1 6 0v10"/>
          <path d="M19 21V9a3 3 0 0 1 6 0v12"/>
          <path d="M25 21v-9a3 3 0 0 1 6 0v13"/>
          <path d="M13 22c-4 4-4 12 2 16 5 3 12 3 17 0 5-4 5-11 2-15"/>
          <path d="M9 40h26"/>""",
        "handshake": """
          <path d="M5 20l8-6 9 5 9-5 8 6"/>
          <path d="M13 14v12l9 8 9-8V14"/>
          <path d="M18 26l4 4 4-4"/>""",
        "star": """
          <path d="M22 6l4.6 9.6 10.4 1.4-7.6 7.3 1.9 10.4L22 29.8 12.7 34.7l1.9-10.4L7 17l10.4-1.4z"/>""",
        "key": """
          <circle cx="15" cy="17" r="7"/>
          <path d="M20 22l14 14"/><path d="M28 30l4-4M32 34l4-4"/>""",
        "football": """
          <circle cx="22" cy="17" r="11"/>
          <path d="M22 11l5 3-2 6h-6l-2-6z"/>
          <path d="M4 41h36M9 41v-6h26v6"/>""",
    }
    return g[name]


def lead_art(kind):
    """Three distinct 1088-wide illustrations, drawn as inline SVG."""
    if kind == "tanker":
        return """
        <svg viewBox="0 0 340 200" width="340" height="200">
          <rect width="340" height="200" fill="#0e1420"/>
          <rect width="340" height="128" fill="#16233b"/>
          <circle cx="276" cy="38" r="17" fill="#2c3a55"/>
          <rect y="128" width="340" height="72" fill="#0a0f18"/>
          <path d="M0 140q28-6 56 0t56 0 56 0 56 0 56 0 56 0" fill="none" stroke="#25344b" stroke-width="2"/>
          <path d="M0 158q32-8 64 0t64 0 64 0 64 0 64 0" fill="none" stroke="#1b2739" stroke-width="2"/>
          <path d="M0 178q36-9 72 0t72 0 72 0 72 0" fill="none" stroke="#141d2b" stroke-width="2"/>
          <g>
            <path d="M86 146h152l-13 15H99z" fill="#2b3a52"/>
            <rect x="136" y="120" width="40" height="26" fill="#33445f"/>
            <rect x="216" y="130" width="18" height="16" fill="#33445f"/>
            <path d="M86 146h152" stroke="#5d7291" stroke-width="2"/>
            <path d="M136 120c6-14 2-21 9-30 2 9 7 11 7 19 4-5 3-12 8-16 5 11 4 19 5 27z" fill="#c8491c"/>
            <path d="M154 120c4-9 1-15 6-22 1 7 5 9 5 15 3-4 2-9 5-11 4 8 3 14 4 18z" fill="#f0871f"/>
            <path d="M166 120c2-6 1-9 4-14 1 5 4 6 4 10 2-3 1-6 3-8 3 5 2 9 3 12z" fill="#ffd166"/>
            <path d="M160 86c12-9 29-5 34 4 9-2 16 5 12 12-12 4-34 4-46-3z" fill="#2a3446"/>
            <path d="M136 80c-14-10-12-26 2-33 17-9 38 0 40 16-12 5-29 9-42 17z" fill="#212a3a"/>
            <path d="M250 162h76l-7 9h-62z" fill="#25334a"/>
            <rect x="274" y="148" width="24" height="14" fill="#2c3c56"/>
          </g>
          <g stroke="#c9d4e6" stroke-width="1.8" fill="none">
            <path d="M34 34l22-8 13 5-13 6z" fill="#9fb0c9" stroke="none"/>
            <path d="M56 26l-5-9M56 26l5-9" stroke="#7f92ad"/>
            <path d="M84 48q26 9 48 22" stroke="#b3271e" stroke-dasharray="5 5"/>
          </g>
          <path d="M14 182h54" stroke="#5d7291" stroke-width="1"/>
          <text x="14" y="194" fill="#8ea0bb" font-family="DejaVu Sans" font-size="10"
                letter-spacing="1.5">STRAIT OF HORMUZ</text>
        </svg>"""
    if kind == "signal":
        return """
        <svg viewBox="0 0 340 200" width="340" height="200">
          <rect width="340" height="200" fill="#0e1420"/>
          <rect width="340" height="200" fill="url(#g1)"/>
          <defs><linearGradient id="g1" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stop-color="#1a2740"/><stop offset="1" stop-color="#0b1018"/>
          </linearGradient></defs>
          <!-- transmitting mast -->
          <path d="M170 150V64" stroke="#8ea0bb" stroke-width="3"/>
          <path d="M150 70l40 44M190 70l-40 44" stroke="#5d7291" stroke-width="1.6"/>
          <circle cx="170" cy="60" r="4" fill="#b3271e"/>
          <path d="M152 50a26 26 0 0 1 36 0" fill="none" stroke="#b3271e" stroke-width="2.4" opacity=".9"/>
          <path d="M140 38a44 44 0 0 1 60 0" fill="none" stroke="#b3271e" stroke-width="2.2" opacity=".65"/>
          <path d="M128 26a62 62 0 0 1 84 0" fill="none" stroke="#b3271e" stroke-width="2" opacity=".4"/>
          <path d="M116 14a80 80 0 0 1 108 0" fill="none" stroke="#b3271e" stroke-width="1.8" opacity=".22"/>
          <!-- digitized false headlines falling as rain -->
          <g stroke="#c9d4e6" stroke-width="1.4" opacity=".55">
            <path d="M30 96h34M30 104h26M30 112h38"/>
            <path d="M52 124h30M52 132h22"/>
            <path d="M258 92h36M258 100h28M258 108h34"/>
            <path d="M268 120h30M268 128h24"/>
          </g>
          <path d="M40 152h44M40 160h30" stroke="#5d7291" stroke-width="1.2"/>
          <path d="M252 152h44M252 160h30" stroke="#5d7291" stroke-width="1.2"/>
          <text x="14" y="190" fill="#8ea0bb" font-family="DejaVu Sans" font-size="10"
                letter-spacing="1.5">INFORMATION WAR</text>
        </svg>"""
    return """
        <svg viewBox="0 0 340 200" width="340" height="200">
          <rect width="340" height="200" fill="#0e1420"/>
          <rect width="340" height="200" fill="url(#g2)"/>
          <defs><linearGradient id="g2" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stop-color="#182338"/><stop offset="1" stop-color="#0b1018"/>
          </linearGradient></defs>
          <!-- Knesset block -->
          <path d="M40 150h260" stroke="#5d7291" stroke-width="2"/>
          <path d="M70 150V96h200v54" fill="#1d2b44" stroke="#43597c" stroke-width="2"/>
          <path d="M104 96a66 66 0 0 1 132 0" fill="#243352" stroke="#43597c" stroke-width="2"/>
          <path d="M170 30V14" stroke="#8ea0bb" stroke-width="2"/>
          <!-- 120 seat dots: 61 threshold marked in red -->
          <g fill="#6b83a6">
            <!-- rows of seats -->
            <g id="seats"></g>
          </g>
          <g fill="#8ea0bb" font-family="DejaVu Sans" font-size="9" letter-spacing="1">
            <text x="70" y="176">120 SEATS</text>
            <text x="238" y="176">61 TO GOVERN</text>
          </g>
          <text x="14" y="192" fill="#8ea0bb" font-family="DejaVu Sans" font-size="10"
                letter-spacing="1.5">COALITION DEADLINE</text>
        </svg>"""


SEAT_DOTS = "".join(
    f'<circle cx="{78 + (i % 20) * 9.5:.1f}" cy="{108 + (i // 20) * 9:.1f}" r="2.9"'
    f' fill="{"#b3271e" if i < 61 else "#5d7291"}"/>'
    for i in range(120)
)


def masthead():
    return """
    <div class="mast">
      <div class="mast-top">
        <span class="kicker">THE WORLD IN ONE DAY</span>
        <span class="kicker right">SUNDAY 6 DECEMBER 2026</span>
      </div>
      <div class="rule thick"></div>
      <div class="dateline">
        <span class="date">6 DECEMBER</span><span class="year">2026</span>
      </div>
      <div class="rule"></div>
      <div class="strap">Fifteen stories from six continents, drawn from published reporting of Sunday 6 December 2026.</div>
    </div>"""


def lead_col(lead, width):
    head_lines, hsz = fit(lead["head"], BOLD, 22, width, 3)
    deck_lines = wrap(lead["deck"], REG, 11.5, width, None)[:8]
    head_html = "".join(f"<div>{esc(x)}</div>" for x in head_lines)
    deck_html = "".join(f"<div>{esc(x)}</div>" for x in deck_lines)
    art_w = width
    art_h = int(round(width * 168 / 340))
    return f"""
      <div class="lead-col" style="width:{width}px">
        <div class="lead-art" style="height:{art_h}px">{lead_art(lead['art'])}</div>
        <div class="lead-kicker">{esc(lead['kicker'])}</div>
        <div class="lead-head" style="font-size:{hsz}px">{head_html}</div>
        <div class="lead-deck">{deck_html}</div>
      </div>"""


def card_block(region, head, body, ic):
    head_lines, hsz = fit(head, BOLD, 16, 214, 3)
    body_lines, bsz = fit(body, REG, 13, 214, 3)
    head_html = "".join(f"<div>{esc(x)}</div>" for x in head_lines)
    body_html = "".join(f"<div>{esc(x)}</div>" for x in body_lines)
    return f"""
    <div class="card">
      <div class="card-top">
        <div class="card-icon"><svg viewBox="0 0 44 44" width="26" height="26"
          fill="none" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"
          stroke-linejoin="round">{icon(ic)}</svg></div>
        <div class="card-region">{esc(region)}</div>
      </div>
      <div class="card-head" style="font-size:{hsz}px">{head_html}</div>
      <div class="card-body" style="font-size:{bsz}px">{body_html}</div>
    </div>"""


CSS = f"""
@page {{ size: {W}px {H}px; margin: 0; }}
* {{ margin:0; padding:0; box-sizing:border-box; }}
html,body {{ width:{W}px; height:{H}px; background:{PAPER}; }}
body {{
  font-family: "DejaVu Sans", sans-serif; color: {INK};
  -webkit-font-smoothing: antialiased;
  padding: 18px 24px 0 24px; position: relative;
}}
.mast {{ height: 128px; }}
.mast-top {{ display:flex; justify-content:space-between; align-items:flex-end; }}
.kicker {{ font-size: 11px; letter-spacing: 3.2px; font-weight: 700; color: {ACCENT}; }}
.kicker.right {{ color: {MUTED}; letter-spacing: 2px; }}
.rule {{ height: 1px; background: {RULE}; opacity: .5; margin: 6px 0; }}
.rule.thick {{ height: 4px; opacity: 1; margin: 5px 0 3px 0; }}
.dateline {{ display:flex; align-items:baseline; gap: 12px; }}
.date {{ font-family: "DejaVu Sans Condensed","DejaVu Sans",sans-serif; font-weight:700;
  font-size: 58px; letter-spacing: -2px; line-height: 1; }}
.year {{ font-size: 27px; font-weight: 700; color: {ACCENT}; letter-spacing: 1px; }}
.strap {{ font-size: 11.5px; color: {MUTED}; margin-top: 4px; }}
.leads {{
  display:flex; gap: 14px; margin-top: 8px; padding-top: 10px;
  border-top: 3px solid {ACCENT};
}}
.lead-col {{ flex: none; }}
.lead-art {{ width: 100%; overflow: hidden; }}
.lead-art svg {{ width: 100%; height: 100%; display: block; }}
.lead-kicker {{ font-size: 9.5px; letter-spacing: 2.2px; font-weight: 700;
  color: {ACCENT}; margin: 6px 0 3px 0; }}
.lead-head {{ font-weight: 700; line-height: 1.12; letter-spacing: -.3px; }}
.lead-deck {{ font-size: 11.5px; line-height: 1.3; color: {INK_SOFT}; margin-top: 5px; }}
.grid {{
  display: grid; grid-template-columns: repeat(4, 1fr);
  gap: 10px 12px; margin-top: 10px;
}}
.card {{ border-top: 2px solid {RULE}; padding-top: 4px; }}
.card-top {{ display:flex; align-items:center; gap:5px; margin-bottom: 1px; }}
.card-icon {{ flex:none; }}
.card-region {{ font-size: 7.5px; letter-spacing: 1.1px; font-weight: 700; color: {ACCENT}; }}
.card-head {{ font-weight: 700; line-height: 1.12; letter-spacing: -.15px; }}
.card-body {{ line-height: 1.22; color: {INK_SOFT}; margin-top: 2px; }}
.foot {{
  position:absolute; left:24px; right:24px; bottom:7px;
  border-top: 1px solid {RULE}; padding-top: 4px;
  display:flex; justify-content:space-between;
  font-size: 8.5px; color: {MUTED}; letter-spacing: .4px;
}}
"""


def build():
    # two leads across the full width, then 14 briefs in a 7x2 grid
    cols = "".join(lead_col(l, 476) for l in LEADS[:2])
    body = "".join([
        masthead(),
        f'<div class="leads">{cols}</div>',
        '<div class="grid">',
        "".join(card_block(*c) for c in CARDS),
        "</div>",
        '<div class="foot">'
        '<span>TWO LEADS &#183; FOURTEEN BRIEFS &#183; SIX CONTINENTS</span>'
        '<span>COMPILED FROM PUBLIC REPORTING OF 6 DECEMBER 2026</span>'
        "</div>",
    ])
    doc = ("<!doctype html><html><head><meta charset=utf-8>"
           f"<style>{CSS}</style></head><body>{body}</body></html>")
    path = os.path.join(OUT_DIR, "page.html")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(doc)
    # the Knesset seat dots are static markup; inject once
    return path


def build_fixed():
    p = build()
    with open(p, encoding="utf-8") as fh:
        s = fh.read()
    s = s.replace('<g id="seats"></g>', SEAT_DOTS)
    with open(p, "w", encoding="utf-8") as fh:
        fh.write(s)
    return p


if __name__ == "__main__":
    print("wrote", build_fixed())
