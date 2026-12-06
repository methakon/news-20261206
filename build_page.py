#!/usr/bin/env python3
import html
import os

# News Front Page Generator v3.1
# Fully authored rewrite with high density content for Dec 6, 2026.

W = H = 1024
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")

# Styling constants
INK = "#111827"
PAPER = "#f9fafb"
ACCENT = "#991b1b"
MUTED = "#4b5563"

# Lead Stories
LEADS = [
    {
        "title": "Iran Reports Five Tankers Ablaze; US Probes F-16 Friendly Fire",
        "kicker": "STRAIT OF HORMUZ FLASHPOINT",
        "body": "IRGC Navy claims oil tankers exploded during ship-to-ship transfers. Meanwhile, US investigators examine if friendly fire downed an F-16 off Oman. Pilot rescued by drone boat."
    },
    {
        "title": "Siege at Pakistan Mine: 8 Killed, Dozens Held Hostage",
        "kicker": "BALOCHISTAN CRISIS",
        "body": "Militants strike Barrick Gold's Reko Diq copper-gold project. Foreign nationals among casualties. Military response ongoing as separatists take multiple town sites."
    }
]

# Quick Grid Cards
CARDS = [
    ("UKRAINE", "Kyiv downs 117 drones in massive overnight strike; child injured near Christmas tree."),
    ("NVIDIA", "Shares slide as 10-Q delay and Huang testimony jitters hit AI tech sector."),
    ("SAUDI", "Coalition airstrikes hit Yemen after Houthi missile attack on strategic Red Sea port."),
    ("NATO", "Poland's Sikorski urges NATO to destroy Russian missiles before they enter allied airspace."),
    ("USA", "Fort Hood killer Nidal Hasan executed by firing squad; first military execution since 1961."),
    ("FINANCE", "Bitcoin fails to bounce from 26% weekly drop; trades near $43,700 level."),
]

def get_svg_hormuz():
    return """<svg viewBox="0 0 800 160">
        <rect width="800" height="160" fill="#030712"/>
        <path d="M0 120 Q 200 100 400 120 T 800 120" stroke="#1f2937" fill="none" stroke-width="2"/>
        <rect x="150" y="80" width="100" height="25" fill="#374151" stroke="#4b5563"/>
        <path d="M170 80 L 185 40 L 200 80" fill="#ef4444" opacity="0.9"/>
        <circle cx="550" cy="110" r="6" fill="#0ea5e9"/>
        <text x="565" y="115" fill="#94a3b8" font-size="12">F-16 CRASH SITE</text>
        <text x="20" y="35" fill="#f8fafc" font-size="16" font-weight="bold">THE GULF: MARITIME SECURITY ALERT</text>
    </svg>"""

def get_svg_mine():
    return """<svg viewBox="0 0 800 160">
        <rect width="800" height="160" fill="#18181b"/>
        <path d="M100 130 L 250 40 L 400 130 L 550 60 L 700 130" fill="#27272a" stroke="#3f3f46"/>
        <rect x="300" y="100" width="120" height="35" fill="#451a03"/>
        <text x="315" y="125" fill="#f59e0b" font-size="14" font-weight="bold">REKO DIQ SITE</text>
        <circle cx="300" cy="115" r="5" fill="#ef4444"/>
        <text x="20" y="35" fill="#e4e4e7" font-size="16" font-weight="bold">BALOCHISTAN: SIEGE AT THE FRONTIER</text>
    </svg>"""

def get_html():
    leads_html = "".join([f'<div class="lead"><h3>{l["kicker"]}</h3><h2>{l["title"]}</h2><p>{l["body"]}</p></div>' for l in LEADS])
    cards_html = "".join([f'<div class="card"><b>{c[0]}</b> {c[1]}</div>' for c in CARDS])
    return f"""
    <html>
    <head><meta charset="utf-8"></head>
    <style>
        body {{ background: {PAPER}; color: {INK}; font-family: sans-serif; padding: 40px; width: 1024px; height: 1024px; overflow: hidden; box-sizing: border-box; }}
        * {{ box-sizing: border-box; }}
        header {{ border-bottom: 8px solid {INK}; margin-bottom: 20px; }}
        h1 {{ font-size: 55px; text-align: center; margin: 0; font-weight: 900; letter-spacing: -2px; }}
        .date-line {{ display: flex; justify-content: space-between; font-weight: bold; border-bottom: 2px solid {INK}; padding: 5px 0; margin-bottom: 20px; }}
        .leads-grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 40px; }}
        .lead {{ border-bottom: 1px solid #d1d5db; padding-bottom: 15px; }}
        h2 {{ font-size: 26px; margin: 10px 0; line-height: 1.1; font-weight: 800; }}
        h3 {{ color: {ACCENT}; font-size: 14px; letter-spacing: 1px; font-weight: 700; margin: 0; }}
        p {{ font-size: 15px; line-height: 1.4; color: {MUTED}; margin: 0; }}
        .art-container {{ margin: 20px 0; border: 4px solid {INK}; background: #000; }}
        .art-container svg {{ display: block; width: 100%; }}
        .briefs-grid {{ display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 20px; margin-top: 20px; }}
        .card {{ border-top: 2px solid {ACCENT}; padding-top: 8px; font-size: 13px; line-height: 1.3; }}
        .card b {{ display: block; font-size: 11px; letter-spacing: 1px; margin-bottom: 4px; }}
        footer {{ position: absolute; bottom: 40px; left: 40px; right: 40px; border-top: 1px solid {INK}; padding-top: 15px; font-size: 12px; display: flex; justify-content: space-between; font-weight: bold; color: {MUTED}; }}
    </style>
    <body>
        <header><h1>THE GLOBAL CHRONICLE</h1></header>
        <div class="date-line">
            <span>SUNDAY, DECEMBER 6, 2026</span>
            <span>EDITION 3.1 &#183; FINAL</span>
            <span>WORLD NEWS FRONT</span>
        </div>
        <div class="leads-grid">{leads_html}</div>
        <div class="art-container">{get_svg_hormuz()}</div>
        <div class="art-container">{get_svg_mine()}</div>
        <div class="briefs-grid">{cards_html}</div>
        <footer>
            <span>&copy; 2026 HERMES INTELLIGENCE UNIT</span>
            <span>VERIFIED REPORTING FROM SIX CONTINENTS</span>
            <span>AUTONOMOUS AGENT SUBMISSION</span>
        </footer>
    </body>
    </html>
    """

with open(os.path.join(OUT_DIR, "page_v3.html"), "w", encoding="utf-8") as f:
    f.write(get_html())
print("Generated page_v3.html")
