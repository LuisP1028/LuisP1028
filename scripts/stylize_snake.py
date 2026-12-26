#!/usr/bin/env python3
"""
Wrap a raw Platane/snk SVG in a PLATODOOM smoked-amber hologram + graffiti
spray-paint contribution window (zero external requests, pure CSS/SVG, GitHub Camo safe).
"""

import random
import re
import sys
from pathlib import Path


def extract_inner_svg(raw_svg: str) -> tuple[str, str, str]:
    """Extract (viewBox, themed_css, inner_body) from a raw Platane/snk SVG."""
    vb_match = re.search(r'viewBox="([^"]+)"', raw_svg)
    viewbox = vb_match.group(1) if vb_match else "-16 -32 880 192"

    inner = re.sub(r'^[\s\S]*?<svg[^>]*>', '', raw_svg, count=1)
    inner = re.sub(r'</svg>\s*$', '', inner, count=1)
    inner = re.sub(r'<desc>[\s\S]*?</desc>', '', inner)

    style_match = re.search(r'<style>([\s\S]*?)</style>', inner)
    snk_css = style_match.group(1) if style_match else ""
    body = re.sub(r'<style>[\s\S]*?</style>', '', inner, count=1)

    amber_root = (
        ":root{"
        "--cb:rgba(251,191,36,0.13);"
        "--cs:#ff9d00;"
        "--ce:#190e07;"
        "--c0:#190e07;"
        "--c1:#4a1d05;"
        "--c2:#92400e;"
        "--c3:#d97706;"
        "--c4:#fbbf24;"
        "}"
    )
    snk_css = re.sub(r':root\{[^}]*\}', amber_root, snk_css, count=1)

    snk_css += (
        "\n.c{rx:2.4px;ry:2.4px;}"
        "\n.u{rx:2px;ry:2px;opacity:0.92;}"
        "\n.s{filter:url(#snakeGlow);}"
        "\n.s.s0{fill:#fffbeb!important;stroke:#f59e0b;stroke-width:0.9px;}"
        "\n.s.s1{fill:#fbbf24!important;}"
        "\n.s.s2{fill:#f59e0b!important;}"
        "\n.s.s3{fill:#ff4224!important;}"
    )

    return viewbox, snk_css, body


def build_spray_speckles() -> str:
    """Deterministic aerosol spray-paint overspray mist & splatter droplets inside the viewport margins."""
    rng = random.Random(1028)
    clusters = [
        # Upper-left oxblood + amber spray burst
        (72, 76, 78, 34, 46, ["#f59e0b", "#fbbf24", "#7f1d1d", "#ff4224"]),
        # Upper-right amber + gold spray burst
        (882, 78, 80, 34, 42, ["#f59e0b", "#fbbf24", "#7f1d1d", "#fef3c7"]),
        # Lower-left spray splatter
        (82, 240, 86, 26, 36, ["#d97706", "#7f1d1d", "#f59e0b", "#ff4224"]),
        # Lower-right oxblood + amber splatter
        (874, 238, 86, 26, 38, ["#f59e0b", "#fbbf24", "#7f1d1d", "#d97706"]),
        # Top-edge overspray band along paint drips
        (300, 66, 90, 14, 24, ["#f59e0b", "#7f1d1d", "#fbbf24"]),
        (745, 68, 95, 16, 26, ["#7f1d1d", "#f59e0b", "#ff4224"]),
    ]
    dots = []
    for cx, cy, sx, sy, count, colors in clusters:
        for _ in range(count):
            dx = rng.gauss(0, sx * 0.48)
            dy = rng.gauss(0, sy * 0.48)
            x = max(24.0, min(936.0, cx + dx))
            y = max(58.0, min(260.0, cy + dy))
            r = rng.uniform(0.75, 2.7)
            col = rng.choice(colors)
            op = rng.uniform(0.28, 0.80)
            dots.append(f'      <circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.2f}" fill="{col}" fill-opacity="{op:.2f}"/>')
    return "\n".join(dots)


def build_stylized_svg(raw_svg: str) -> str:
    viewbox, snk_css, snk_body = extract_inner_svg(raw_svg)
    speckles = build_spray_speckles()

    tpl = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 310" width="960" height="310" role="img" aria-label="LuisP1028 — PLATODOOM Amber Spray-Paint Contribution Snake">
  <defs>
    <clipPath id="frameClip">
      <rect x="0.5" y="0.5" width="959" height="309" rx="16"/>
    </clipPath>
    <clipPath id="viewportClip">
      <rect x="20" y="57" width="920" height="205" rx="6"/>
    </clipPath>

    <linearGradient id="alleyBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#090503"/>
      <stop offset="48%" stop-color="#170b04"/>
      <stop offset="100%" stop-color="#0b0603"/>
    </linearGradient>

    <linearGradient id="holoGlass" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#221004" stop-opacity="0.72"/>
      <stop offset="50%" stop-color="#361805" stop-opacity="0.56"/>
      <stop offset="100%" stop-color="#1b0c03" stop-opacity="0.78"/>
    </linearGradient>

    <linearGradient id="holoLightBar" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#f59e0b" stop-opacity="0.30"/>
      <stop offset="18%" stop-color="#fffbeb" stop-opacity="1"/>
      <stop offset="50%" stop-color="#fef08a" stop-opacity="1"/>
      <stop offset="82%" stop-color="#fffbeb" stop-opacity="1"/>
      <stop offset="100%" stop-color="#f59e0b" stop-opacity="0.30"/>
    </linearGradient>

    <!-- Aerosol Graffiti Spray Clouds (Oxblood Maroon + Phosphor Amber + Hot Ember) -->
    <radialGradient id="sprayMaroon" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#881c17" stop-opacity="0.62"/>
      <stop offset="52%" stop-color="#5e1914" stop-opacity="0.28"/>
      <stop offset="100%" stop-color="#5e1914" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="sprayAmber" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#f59e0b" stop-opacity="0.38"/>
      <stop offset="50%" stop-color="#b45309" stop-opacity="0.16"/>
      <stop offset="100%" stop-color="#78350f" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="sprayEmber" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#ff4224" stop-opacity="0.30"/>
      <stop offset="55%" stop-color="#b45309" stop-opacity="0.10"/>
      <stop offset="100%" stop-color="#78350f" stop-opacity="0"/>
    </radialGradient>

    <linearGradient id="scanBeam" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#f59e0b" stop-opacity="0"/>
      <stop offset="72%" stop-color="#f59e0b" stop-opacity="0.12"/>
      <stop offset="96%" stop-color="#fbbf24" stop-opacity="0.38"/>
      <stop offset="100%" stop-color="#fffbeb" stop-opacity="0.72"/>
    </linearGradient>

    <linearGradient id="dripAmber" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#f59e0b" stop-opacity="0.96"/>
      <stop offset="72%" stop-color="#d97706" stop-opacity="0.90"/>
      <stop offset="100%" stop-color="#fbbf24" stop-opacity="0.98"/>
    </linearGradient>
    <linearGradient id="dripMaroon" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#881c17" stop-opacity="0.95"/>
      <stop offset="100%" stop-color="#5e1914" stop-opacity="0.90"/>
    </linearGradient>

    <linearGradient id="outerBorder" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#f59e0b" stop-opacity="0.50"/>
      <stop offset="50%" stop-color="#78350f" stop-opacity="0.34"/>
      <stop offset="100%" stop-color="#fbbf24" stop-opacity="0.58"/>
    </linearGradient>

    <pattern id="brickWall" width="44" height="22" patternUnits="userSpaceOnUse">
      <path d="M 0 11 L 44 11 M 22 0 L 22 11 M 0 11 L 0 22 M 44 11 L 44 22" fill="none" stroke="#3a1c0a" stroke-opacity="0.30" stroke-width="0.9"/>
    </pattern>
    <pattern id="holoGrid" width="22" height="22" patternUnits="userSpaceOnUse">
      <path d="M 22 0 L 0 0 0 22" fill="none" stroke="#f59e0b" stroke-opacity="0.07" stroke-width="0.7"/>
    </pattern>
    <pattern id="crtLines" width="4" height="3" patternUnits="userSpaceOnUse">
      <rect width="4" height="1" fill="#000000" fill-opacity="0.18"/>
    </pattern>

    <filter id="snakeGlow" x="-60%" y="-60%" width="220%" height="220%">
      <feDropShadow dx="0" dy="0" stdDeviation="3.4" flood-color="#ff9d00" flood-opacity="0.96"/>
    </filter>
    <filter id="barGlow" x="-10%" y="-80%" width="120%" height="260%">
      <feDropShadow dx="0" dy="0" stdDeviation="3.8" flood-color="#fbbf24" flood-opacity="0.86"/>
    </filter>
    <filter id="boxGlow" x="-5%" y="-8%" width="110%" height="116%">
      <feDropShadow dx="0" dy="0" stdDeviation="8" flood-color="#f59e0b" flood-opacity="0.28"/>
    </filter>
  </defs>

  <style><![CDATA[
    .mono {
      font-family: ui-monospace, SFMono-Regular, "SF Mono", Menlo, Consolas, "Liberation Mono", monospace;
    }
    .pulse-dot {
      animation: dotPulse 2.4s ease-in-out infinite;
    }
    @keyframes dotPulse {
      0%, 100% { opacity: 1; }
      50% { opacity: 0.4; }
    }
    .light-bar {
      animation: barPulse 3.8s ease-in-out infinite;
    }
    @keyframes barPulse {
      0%, 100% { opacity: 0.84; }
      50% { opacity: 1; }
    }
    .scan-beam {
      animation: scanMove 6.4s linear -2.1s infinite;
    }
    @keyframes scanMove {
      0% { transform: translateY(-38px); opacity: 0; }
      10% { opacity: 0.9; }
      88% { opacity: 0.9; }
      100% { transform: translateY(212px); opacity: 0; }
    }
    .ember-a { animation: emberFloat 6.2s linear -1.2s infinite; }
    .ember-b { animation: emberFloat 7.6s linear -3.4s infinite; }
    .ember-c { animation: emberFloat 5.8s linear -4.8s infinite; }
    @keyframes emberFloat {
      0% { transform: translate(0px, 18px); opacity: 0; }
      20% { opacity: 0.88; }
      80% { opacity: 0.62; }
      100% { transform: translate(8px, -38px); opacity: 0; }
    }
    __SNK_CSS__
  ]]></style>

  <g clip-path="url(#frameClip)">
    <!-- 1. Smoked-Obsidian Brick Alley Base -->
    <rect width="960" height="310" fill="url(#alleyBg)"/>
    <rect width="960" height="310" fill="url(#brickWall)"/>

    <!-- 2. Translucent Smoked-Amber Hologram Container -->
    <rect x="16" y="18" width="928" height="274" rx="13" fill="url(#holoGlass)" stroke="#fbbf24" stroke-opacity="0.84" stroke-width="1.5" filter="url(#boxGlow)"/>

    <!-- Smoked Header and Footer Backing Bands -->
    <path d="M 29 20 L 931 20 Q 942 20 942 31 L 942 56 L 18 56 L 18 31 Q 18 20 29 20 Z" fill="#130702" fill-opacity="0.56"/>
    <path d="M 18 262 L 942 262 L 942 279 Q 942 290 931 290 L 29 290 Q 18 290 18 279 Z" fill="#130702" fill-opacity="0.60"/>

    <!-- Emissive Top and Bottom Light Bars -->
    <rect x="38" y="21" width="884" height="3.6" rx="1.8" fill="url(#holoLightBar)" filter="url(#barGlow)" class="light-bar"/>
    <rect x="38" y="285.5" width="884" height="3.6" rx="1.8" fill="url(#holoLightBar)" filter="url(#barGlow)" class="light-bar"/>

    <!-- 4 Tactical Corner Reticle Brackets (.holo-corner) -->
    <g fill="none" stroke="#fef08a" stroke-width="2" stroke-linecap="round">
      <path d="M 10 36 L 10 16 Q 10 12 14 12 L 34 12"/>
      <path d="M 926 12 L 946 12 Q 950 12 950 16 L 950 36"/>
      <path d="M 10 274 L 10 294 Q 10 298 14 298 L 34 298"/>
      <path d="M 926 298 L 946 298 Q 950 298 950 294 L 950 274"/>
    </g>

    <!-- Window Header Row -->
    <circle cx="36" cy="41.5" r="3.4" fill="#92400e"/>
    <circle cx="48" cy="41.5" r="3.4" fill="#f59e0b"/>
    <circle cx="60" cy="41.5" r="3.4" fill="#ff4224" class="pulse-dot"/>
    <text x="74" y="45" class="mono" font-size="10.2" font-weight="700" letter-spacing="1.4" fill="#fde68a">CONTRIBUTION SNAKE // PLATODOOM · SPRAY-GRID</text>

    <circle cx="852" cy="41.5" r="2.7" fill="#fbbf24" class="pulse-dot"/>
    <text x="860" y="44.8" class="mono" font-size="9.5" font-weight="600" letter-spacing="0.9" fill="#fbbf24">588nm · LIVE</text>
    <line x1="20" y1="56" x2="940" y2="56" stroke="#fbbf24" stroke-opacity="0.32" stroke-width="1"/>

    <!-- 3. Clipped Hologram Viewport with Graffiti Spray-Paint Art + Live Platane/snk Grid -->
    <g clip-path="url(#viewportClip)">
      <rect x="20" y="57" width="920" height="205" fill="url(#holoGrid)"/>

      <!-- Rich Aerosol Graffiti Mist Clouds (Oxblood Maroon + Amber + Ember) -->
      <ellipse cx="78" cy="96" rx="135" ry="74" fill="url(#sprayMaroon)"/>
      <ellipse cx="888" cy="222" rx="145" ry="78" fill="url(#sprayMaroon)"/>
      <ellipse cx="878" cy="86" rx="145" ry="72" fill="url(#sprayAmber)"/>
      <ellipse cx="106" cy="236" rx="140" ry="70" fill="url(#sprayAmber)"/>
      <ellipse cx="320" cy="72" rx="110" ry="38" fill="url(#sprayEmber)"/>
      <ellipse cx="738" cy="76" rx="115" ry="42" fill="url(#sprayMaroon)"/>

      <!-- Ghosted Street-Stencil Watermark Behind Grid -->
      <text x="480" y="182" text-anchor="middle" class="mono" font-size="88" font-weight="900" letter-spacing="18" fill="#fbbf24" fill-opacity="0.045">PLATODOOM</text>

      <!-- Street-Art Diagonal Wildstyle Accent Strokes in Viewport Corners -->
      <g stroke-linecap="round" opacity="0.38">
        <path d="M 24 252 L 56 214 M 36 258 L 68 220" stroke="#881c17" stroke-width="4.5"/>
        <path d="M 48 258 L 66 237" stroke="#f59e0b" stroke-width="2.2"/>
        <path d="M 896 96 L 934 58 M 910 96 L 940 66" stroke="#d97706" stroke-width="3.8"/>
        <path d="M 884 86 L 906 64" stroke="#881c17" stroke-width="2.5"/>
      </g>

      <!-- Aerosol Spray-Paint Mist Droplets -->
      <g>
__SPECKLES__
      </g>

      <!-- Fresh Graffiti Aerosol Paint Drips Hanging Organically From Top Rail -->
      <g opacity="0.90">
        <path d="M 88 57 L 88 79 C 88 84 93.5 84 93.5 79 L 93.5 57 Z" fill="url(#dripMaroon)"/>
        <path d="M 97 57 L 97 68 C 97 71.5 100.5 71.5 100.5 68 L 100.5 57 Z" fill="url(#dripAmber)"/>
        <circle cx="98.7" cy="68.5" r="1.0" fill="#fffbeb" fill-opacity="0.75"/>

        <path d="M 284 57 L 284 74 C 284 78.5 289 78.5 289 74 L 289 57 Z" fill="url(#dripAmber)"/>
        <circle cx="286.5" cy="74.5" r="1.15" fill="#fffbeb" fill-opacity="0.80"/>
        <path d="M 294 57 L 294 65 C 294 68 297.5 68 297.5 65 L 297.5 57 Z" fill="url(#dripMaroon)"/>

        <path d="M 740 57 L 740 82 C 740 87 746 87 746 82 L 746 57 Z" fill="url(#dripMaroon)"/>
        <path d="M 751 57 L 751 71 C 751 74.5 755 74.5 755 71 L 755 57 Z" fill="url(#dripAmber)"/>
        <circle cx="753" cy="71.5" r="1.0" fill="#fffbeb" fill-opacity="0.75"/>
        <path d="M 852 57 L 852 75 C 852 79.5 856.5 79.5 856.5 75 L 856.5 57 Z" fill="url(#dripAmber)"/>
        <circle cx="854.2" cy="75.5" r="1.0" fill="#fffbeb" fill-opacity="0.75"/>
      </g>

      <!-- Nested Live Platane/snk Animated Contribution Grid -->
      <svg x="26" y="65" width="908" height="192" viewBox="__VIEWBOX__" preserveAspectRatio="xMidYMid meet">
        __SNK_BODY__
      </svg>

      <!-- Floating Phosphor Aerosol Embers -->
      <circle cx="176" cy="236" r="1.5" fill="#fbbf24" class="ember-a"/>
      <circle cx="492" cy="242" r="1.4" fill="#fef3c7" class="ember-b"/>
      <circle cx="798" cy="232" r="1.6" fill="#ff9d00" class="ember-c"/>

      <!-- Sweeping Amber Hologram Laser Scan Beam -->
      <g class="scan-beam">
        <rect x="20" y="57" width="920" height="32" fill="url(#scanBeam)"/>
        <line x1="20" y1="89" x2="940" y2="89" stroke="#fffbeb" stroke-opacity="0.72" stroke-width="1.1"/>
      </g>

      <!-- Subtle CRT Scanlines -->
      <rect x="20" y="57" width="920" height="205" fill="url(#crtLines)"/>
    </g>

    <!-- 4. Bottom Telemetry and Amber Contribution Legend -->
    <line x1="20" y1="262" x2="940" y2="262" stroke="#fbbf24" stroke-opacity="0.28" stroke-width="1"/>
    <text x="34" y="277" class="mono" font-size="9.2" font-weight="600" letter-spacing="1.0" fill="#e5b16a">SPRAY-PAINT ENGINE · AUTO-SYNCED DAILY</text>

    <g transform="translate(766, 267)">
      <text x="0" y="10" class="mono" font-size="8.8" font-weight="600" letter-spacing="0.8" fill="#d99b4e">LESS</text>
      <rect x="34" y="1.5" width="9.5" height="9.5" rx="2" fill="#190e07" stroke="#fbbf24" stroke-opacity="0.28" stroke-width="0.8"/>
      <rect x="47" y="1.5" width="9.5" height="9.5" rx="2" fill="#4a1d05"/>
      <rect x="60" y="1.5" width="9.5" height="9.5" rx="2" fill="#92400e"/>
      <rect x="73" y="1.5" width="9.5" height="9.5" rx="2" fill="#d97706"/>
      <rect x="86" y="1.5" width="9.5" height="9.5" rx="2" fill="#fbbf24"/>
      <text x="103" y="10" class="mono" font-size="8.8" font-weight="600" letter-spacing="0.8" fill="#fbbf24">MORE</text>
    </g>

    <!-- Outer Frame Stroke -->
    <rect x="0.75" y="0.75" width="958.5" height="308.5" rx="16" fill="none" stroke="url(#outerBorder)" stroke-width="1.5"/>
  </g>
</svg>
'''
    return (
        tpl.replace('__SNK_CSS__', snk_css)
           .replace('__SPECKLES__', speckles)
           .replace('__VIEWBOX__', viewbox)
           .replace('__SNK_BODY__', snk_body)
    )


def main() -> int:
    if len(sys.argv) != 3:
        print(f"Usage: {sys.argv[0]} <input_raw_snake.svg> <output_stylized_snake.svg>", file=sys.stderr)
        return 2
    in_path = Path(sys.argv[1])
    out_path = Path(sys.argv[2])
    raw = in_path.read_text(encoding="utf-8")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(build_stylized_svg(raw), encoding="utf-8")
    print(f"Stylized {in_path} -> {out_path} ({out_path.stat().st_size:,} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
