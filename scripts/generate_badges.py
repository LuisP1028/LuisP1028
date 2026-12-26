#!/usr/bin/env python3
"""Regenerate custom smoked-amber PLATODOOM SVG badges in assets/badges/."""

from pathlib import Path

OUT_DIR = Path(__file__).resolve().parent.parent / "assets" / "badges"

BADGES = [
    ("portfolio.svg",         "Portfolio",    "platodoom.com",      76, 106, "#d97706", "#140900"),
    ("flagship-cli.svg",      "Flagship CLI", "platodoom-cli",      90,  98, "#2b1504", "#fef3c7"),
    ("platodoom-copilot.svg", "Meeting AI",   "PLATODOOM-COPILOT",  82, 148, "#2b1504", "#fef3c7"),
    ("github.svg",            "GitHub",       "@LuisP1028",         58,  86, "#2b1504", "#fef3c7"),
]


def main() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    h = 26
    for fname, ltxt, rtxt, lw, rw, rbg, rfg in BADGES:
        tw = lw + rw
        svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{tw}" height="{h}" viewBox="0 0 {tw} {h}" role="img" aria-label="{ltxt}: {rtxt}">
  <defs>
    <clipPath id="r">
      <rect width="{tw}" height="{h}" rx="4" fill="#fff"/>
    </clipPath>
  </defs>
  <g clip-path="url(#r)">
    <rect width="{lw}" height="{h}" fill="#1a120a"/>
    <rect x="{lw}" width="{rw}" height="{h}" fill="{rbg}"/>
  </g>
  <rect x="0.5" y="0.5" width="{tw - 1}" height="{h - 1}" rx="3.5" fill="none" stroke="#fbbf24" stroke-opacity="0.30" stroke-width="1"/>
  <g text-anchor="middle" font-family="Verdana,Geneva,DejaVu Sans,sans-serif" font-size="11" font-weight="700" text-rendering="geometricPrecision">
    <text x="{lw / 2:.1f}" y="17" fill="#d6c5ae">{ltxt}</text>
    <text x="{lw + rw / 2:.1f}" y="17" fill="{rfg}">{rtxt}</text>
  </g>
</svg>
'''
        (OUT_DIR / fname).write_text(svg, encoding="utf-8")
    print(f"Generated {len(BADGES)} badges in {OUT_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
