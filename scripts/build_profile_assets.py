"""
Build all visual SVG assets for @MrLouisEmmanuel GitHub Profile
(Editorial Optical Studio — Dark & Light dual-theme).

Run:
    python scripts/build_profile_assets.py
"""

from __future__ import annotations

import base64
import io
import json
import re
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
SOURCE = ASSETS / "source"
STACK_DIR = ASSETS / "stack"


def encode_jpeg_square(src_path: Path, size: int = 260, quality: int = 86) -> str:
    with Image.open(src_path) as im:
        im = im.convert("RGB")
        w, h = im.size
        side = min(w, h)
        left = (w - side) // 2
        top = (h - side) // 2
        im = im.crop((left, top, left + side, top + side))
        im = im.resize((size, size), Image.Resampling.LANCZOS)
        buf = io.BytesIO()
        im.save(buf, format="JPEG", quality=quality, optimize=True)
        b64 = base64.b64encode(buf.getvalue()).decode("ascii")
        return f"data:image/jpeg;base64,{b64}"


def encode_png_rgba(src_path: Path, size: int = 72) -> str:
    with Image.open(src_path) as im:
        im = im.convert("RGBA")
        im = im.resize((size, size), Image.Resampling.LANCZOS)
        buf = io.BytesIO()
        im.save(buf, format="PNG", optimize=True)
        b64 = base64.b64encode(buf.getvalue()).decode("ascii")
        return f"data:image/png;base64,{b64}"


def build_hero_svg(theme: str, avatar_uri: str, usk_uri: str) -> str:
    is_dark = theme == "dark"

    if is_dark:
        bg_a = "#111113"
        bg_b = "#171412"
        bg_c = "#141914"
        border = "#363332"
        surface = "#1b1b1f"
        surface_pill = "#1e1e23"
        accent = "#ff9a52"
        accent_soft_bg = "#35251c"
        accent_soft_border = "#5e3d28"
        reticle = "#93603a"
        grid_stroke = "#78543c"
        grid_opacity = "0.14"
        text_primary = "#ffffff"
        text_secondary = "#eae6e1"
        text_muted = "#c3bfbb"
        beam_a = "#ffb35c"
        beam_b = "#5fa36c"
        orb_gold = "#ffaa5c"
        orb_amber = "#f5d36c"
        orb_leaf = "#7ec489"
        usk_pill_bg = "#1b1b1f"
        usk_pill_border = "#363332"
        photo_glow = "rgba(255, 154, 82, 0.28)"
    else:
        bg_a = "#fcfaf8"
        bg_b = "#f8f0e7"
        bg_c = "#f2f5ef"
        border = "#e5dcd3"
        surface = "#ffffff"
        surface_pill = "#f6efe9"
        accent = "#b94b16"
        accent_soft_bg = "#fbe8da"
        accent_soft_border = "#e7b999"
        reticle = "#b9825c"
        grid_stroke = "#b9825c"
        grid_opacity = "0.14"
        text_primary = "#211c19"
        text_secondary = "#4d423b"
        text_muted = "#6e6157"
        beam_a = "#df7b35"
        beam_b = "#6aa876"
        orb_gold = "#d96b27"
        orb_amber = "#d49a2a"
        orb_leaf = "#5f9d6b"
        usk_pill_bg = "#ffffff"
        usk_pill_border = "#e5dcd3"
        photo_glow = "rgba(185, 75, 22, 0.16)"

    # Layered Forest Ember Bokeh particles (deterministic, varied speeds/paths for smooth organic loop)
    orbs = [
        # (cx, cy, r, color, opacity, dur, delay, cls)
        (82, 210, 2.8, orb_gold, 0.55, 9.5, -1.2, "f1"),
        (165, 195, 4.2, orb_amber, 0.35, 13.0, -4.0, "f2"),
        (240, 225, 2.2, orb_gold, 0.50, 8.8, -2.5, "f1"),
        (312, 200, 5.6, orb_leaf, 0.24, 15.2, -6.1, "f3"),
        (398, 220, 3.0, orb_gold, 0.48, 10.4, -0.8, "f2"),
        (476, 185, 2.4, orb_amber, 0.52, 9.2, -5.3, "f1"),
        (548, 215, 6.2, orb_gold, 0.22, 16.0, -8.4, "f3"),
        (625, 205, 3.4, orb_leaf, 0.32, 11.8, -3.1, "f2"),
        (704, 228, 2.5, orb_gold, 0.56, 8.6, -6.7, "f1"),
        (772, 192, 5.0, orb_amber, 0.30, 14.2, -2.0, "f3"),
        (838, 218, 3.2, orb_gold, 0.46, 10.8, -7.2, "f2"),
        (890, 198, 2.6, orb_leaf, 0.36, 12.1, -4.5, "f1"),
        (132, 140, 2.0, orb_amber, 0.42, 11.2, -9.0, "f2"),
        (430, 145, 2.1, orb_gold, 0.38, 10.1, -3.7, "f1"),
        (670, 132, 4.0, orb_gold, 0.26, 13.8, -5.9, "f3"),
        (812, 138, 2.4, orb_amber, 0.48, 9.6, -1.5, "f1"),
        (865, 110, 3.8, orb_gold, 0.30, 12.7, -8.1, "f2"),
        (590, 96, 2.0, orb_leaf, 0.34, 11.5, -2.9, "f2"),
    ]

    orb_markup = []
    for cx, cy, r, col, op, dur, delay, cls in orbs:
        orb_markup.append(
            f'    <circle class="{cls}" cx="{cx}" cy="{cy}" r="{r}" fill="{col}" '
            f'opacity="{op}" style="animation-duration:{dur}s;animation-delay:{delay}s;"/>'
        )
    orbs_str = "\n".join(orb_markup)

    # Note: No 4 corner brackets; USK emblem sized cleanly to the right-hand academic line;
    # Full name "Hi, I’m Louis Emmanuel Ojahan Hutapea"; "West Java, Indonesia".
    return f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="920" height="244" viewBox="0 0 920 244" role="img" aria-label="Hi, I'm Louis Emmanuel Ojahan Hutapea — Software Engineer specializing in AI/ML, Computer Vision &amp; Full-Stack">
  <title>Louis Emmanuel Ojahan Hutapea — Editorial Optical Studio</title>
  <defs>
    <clipPath id="cardClip">
      <rect x="1" y="1" width="918" height="242" rx="14"/>
    </clipPath>
    <clipPath id="avatarClip">
      <circle cx="104" cy="122" r="54"/>
    </clipPath>

    <linearGradient id="bgBase" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{bg_a}"/>
      <stop offset="56%" stop-color="{bg_b}"/>
      <stop offset="100%" stop-color="{bg_c}"/>
    </linearGradient>

    <radialGradient id="amberGlow" cx="78%" cy="32%" r="48%">
      <stop offset="0%" stop-color="{beam_a}" stop-opacity="0.22"/>
      <stop offset="52%" stop-color="{beam_a}" stop-opacity="0.06"/>
      <stop offset="100%" stop-color="{beam_a}" stop-opacity="0"/>
    </radialGradient>

    <radialGradient id="forestGlow" cx="22%" cy="82%" r="46%">
      <stop offset="0%" stop-color="{beam_b}" stop-opacity="0.18"/>
      <stop offset="55%" stop-color="{beam_b}" stop-opacity="0.04"/>
      <stop offset="100%" stop-color="{beam_b}" stop-opacity="0"/>
    </radialGradient>

    <linearGradient id="scrimGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{bg_a}" stop-opacity="0.58"/>
      <stop offset="52%" stop-color="{bg_a}" stop-opacity="0.34"/>
      <stop offset="100%" stop-color="{bg_a}" stop-opacity="0.16"/>
    </linearGradient>

    <linearGradient id="sunBeam" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{beam_a}" stop-opacity="0.11"/>
      <stop offset="50%" stop-color="{beam_a}" stop-opacity="0.03"/>
      <stop offset="100%" stop-color="{beam_a}" stop-opacity="0"/>
    </linearGradient>

    <pattern id="opticalGrid" width="24" height="24" patternUnits="userSpaceOnUse">
      <path d="M 24 0 L 0 0 0 24" fill="none" stroke="{grid_stroke}" stroke-opacity="{grid_opacity}" stroke-width="1"/>
    </pattern>

    <filter id="softGlow" x="-30%" y="-30%" width="160%" height="160%">
      <feGaussianBlur stdDeviation="2.2"/>
    </filter>
  </defs>

  <style>
    .sans {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'Inter', Helvetica, Arial, sans-serif; }}
    .mono {{ font-family: 'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; }}

    @keyframes spinReticle {{
      from {{ transform: rotate(0deg); }}
      to   {{ transform: rotate(360deg); }}
    }}
    @keyframes pulseDot {{
      0%, 100% {{ opacity: 1; }}
      50%      {{ opacity: 0.35; }}
    }}
    @keyframes driftAmbient {{
      0%, 100% {{ transform: translate(0px, 0px) scale(1); }}
      50%      {{ transform: translate(-18px, 8px) scale(1.06); }}
    }}
    @keyframes driftForest {{
      0%, 100% {{ transform: translate(0px, 0px) scale(1); }}
      50%      {{ transform: translate(20px, -10px) scale(1.05); }}
    }}
    @keyframes floatUpA {{
      0%   {{ transform: translate(0px, 16px); opacity: 0; }}
      18%  {{ opacity: 0.65; }}
      80%  {{ opacity: 0.45; }}
      100% {{ transform: translate(16px, -195px); opacity: 0; }}
    }}
    @keyframes floatUpB {{
      0%   {{ transform: translate(0px, 12px); opacity: 0; }}
      22%  {{ opacity: 0.5; }}
      78%  {{ opacity: 0.35; }}
      100% {{ transform: translate(-18px, -185px); opacity: 0; }}
    }}
    @keyframes floatUpC {{
      0%   {{ transform: translate(0px, 18px); opacity: 0; }}
      25%  {{ opacity: 0.35; }}
      75%  {{ opacity: 0.25; }}
      100% {{ transform: translate(10px, -170px); opacity: 0; }}
    }}
    @keyframes beamBreath {{
      0%, 100% {{ opacity: 0.55; transform: translateX(0px); }}
      50%      {{ opacity: 0.95; transform: translateX(14px); }}
    }}

    .reticle-ring {{
      transform-box: fill-box;
      transform-origin: center;
      animation: spinReticle 46s linear infinite;
    }}
    .status-dot {{
      animation: pulseDot 2.4s ease-in-out infinite;
    }}
    .glow-amber {{
      transform-origin: 720px 80px;
      animation: driftAmbient 14s ease-in-out infinite;
    }}
    .glow-forest {{
      transform-origin: 200px 200px;
      animation: driftForest 17s ease-in-out infinite;
    }}
    .beam-layer {{
      animation: beamBreath 11s ease-in-out infinite;
    }}
    .f1 {{ animation-name: floatUpA; animation-timing-function: linear; animation-iteration-count: infinite; }}
    .f2 {{ animation-name: floatUpB; animation-timing-function: linear; animation-iteration-count: infinite; }}
    .f3 {{ animation-name: floatUpC; animation-timing-function: linear; animation-iteration-count: infinite; filter: url(#softGlow); }}
  </style>

  <!-- Clipped Banner Surface -->
  <g clip-path="url(#cardClip)">
    <!-- Base Editorial Gradient -->
    <rect x="0" y="0" width="920" height="244" fill="url(#bgBase)"/>

    <!-- Ambient Forest & Warm Amber Breathing Glows -->
    <ellipse class="glow-amber" cx="725" cy="76" rx="340" ry="170" fill="url(#amberGlow)"/>
    <ellipse class="glow-forest" cx="195" cy="205" rx="320" ry="155" fill="url(#forestGlow)"/>

    <!-- Soft Diagonal Forest Light Beams -->
    <g class="beam-layer">
      <polygon points="510,0 640,0 490,244 375,244" fill="url(#sunBeam)"/>
      <polygon points="710,0 825,0 685,244 585,244" fill="url(#sunBeam)"/>
    </g>

    <!-- Floating Forest Ember Bokeh Particles -->
    <g>
{orbs_str}
    </g>

    <!-- Contrast Scrim + Subtle Optical Grid -->
    <rect x="0" y="0" width="920" height="244" fill="url(#scrimGrad)"/>
    <rect x="0" y="0" width="920" height="244" fill="url(#opticalGrid)"/>

    <!-- LEFT: Profile Illustration inside Rotating Optical Reticle -->
    <g>
      <!-- Outer Rotating Dashed Reticle Ring -->
      <g class="reticle-ring">
        <circle cx="104" cy="122" r="68" fill="none" stroke="{reticle}" stroke-width="1.2" stroke-dasharray="5 7"/>
        <circle cx="36" cy="122" r="2.8" fill="{accent}"/>
        <circle cx="172" cy="122" r="2.8" fill="{accent}"/>
        <circle cx="104" cy="54" r="2.2" fill="{reticle}"/>
        <circle cx="104" cy="190" r="2.2" fill="{reticle}"/>
      </g>

      <!-- Subtle Crosshair Ticks -->
      <g stroke="{accent}" stroke-width="1.2" opacity="0.58">
        <line x1="28" y1="122" x2="43" y2="122"/>
        <line x1="165" y1="122" x2="180" y2="122"/>
        <line x1="104" y1="46" x2="104" y2="61"/>
        <line x1="104" y1="183" x2="104" y2="198"/>
      </g>

      <!-- Warm Halo Behind Photo -->
      <circle cx="104" cy="122" r="57" fill="{photo_glow}"/>

      <!-- Circular Profile Photo -->
      <image x="50" y="68" width="108" height="108"
        xlink:href="{avatar_uri}"
        preserveAspectRatio="xMidYMid slice" clip-path="url(#avatarClip)"/>

      <!-- Crisp Accent Rim -->
      <circle cx="104" cy="122" r="54.5" fill="none" stroke="{accent}" stroke-width="2"/>
    </g>

    <!-- RIGHT: Editorial Identity Stack -->
    <g>
      <!-- Top Row: Eyebrow Left + USK Logo & Academic Metadata Right -->
      <text x="200" y="57" class="mono" font-size="10.5" font-weight="600" letter-spacing="1.7" fill="{accent}">A SPACE FOR POSSIBILITY</text>

      <!-- Right-aligned USK Logo + Academic Credentials (matched cleanly to text height) -->
      <g>
        <rect x="544" y="39" width="348" height="28" rx="8" fill="{usk_pill_bg}" fill-opacity="0.82" stroke="{usk_pill_border}" stroke-width="1"/>
        <image x="553" y="43.5" width="19" height="19"
          xlink:href="{usk_uri}" preserveAspectRatio="xMidYMid meet"/>
        <text x="579" y="56.5" class="sans" font-size="11.2" font-weight="500" fill="{text_muted}">Universitas Syiah Kuala  ·  Bachelor Engineering  ·  GPA 3.57</text>
      </g>

      <!-- Headline: Full Name -->
      <text x="200" y="106" class="sans" font-size="27" font-weight="700" letter-spacing="-0.4" fill="{text_primary}">Hi, I’m Louis Emmanuel Ojahan Hutapea</text>

      <!-- Subtitle -->
      <text x="200" y="136" class="sans" font-size="14.5" font-weight="400" fill="{text_secondary}">Software Engineer · AI/ML, Computer Vision &amp; Full-Stack</text>

      <!-- Bottom Pills: Availability + West Java, Indonesia -->
      <g transform="translate(200, 158)">
        <!-- Pill 1: Open to connecting -->
        <rect x="0" y="0" width="158" height="30" rx="15" fill="{accent_soft_bg}" stroke="{accent_soft_border}" stroke-width="1"/>
        <circle class="status-dot" cx="16" cy="15" r="3.8" fill="{accent}"/>
        <text x="27" y="19" class="sans" font-size="12" font-weight="600" fill="{accent}">Open to connecting</text>

        <!-- Pill 2: West Java, Indonesia -->
        <rect x="169" y="0" width="166" height="30" rx="15" fill="{surface_pill}" stroke="{border}" stroke-width="1"/>
        <path d="M186 10.8a3.6 3.6 0 0 0-3.6 3.6c0 2.5 3.6 6.2 3.6 6.2s3.6-3.7 3.6-6.2a3.6 3.6 0 0 0-3.6-3.6zm0 4.9a1.3 1.3 0 1 1 0-2.6 1.3 1.3 0 0 1 0 2.6z" fill="{accent}"/>
        <text x="197" y="19" class="sans" font-size="12" font-weight="500" fill="{text_muted}">West Java, Indonesia</text>
      </g>
    </g>
  </g>

  <!-- Crisp Outer Editorial Frame (no corner brackets) -->
  <rect x="1" y="1" width="918" height="242" rx="14" fill="none" stroke="{border}" stroke-width="1.2"/>
</svg>
'''


def build_divider_svg(theme: str) -> str:
    is_dark = theme == "dark"
    line = "#363332" if is_dark else "#e5dcd3"
    accent = "#ff9a52" if is_dark else "#b94b16"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="920" height="16" viewBox="0 0 920 16" role="presentation">
  <defs>
    <linearGradient id="divGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{line}" stop-opacity="0"/>
      <stop offset="18%" stop-color="{line}" stop-opacity="1"/>
      <stop offset="50%" stop-color="{accent}" stop-opacity="0.75"/>
      <stop offset="82%" stop-color="{line}" stop-opacity="1"/>
      <stop offset="100%" stop-color="{line}" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <line x1="0" y1="8" x2="920" y2="8" stroke="url(#divGrad)" stroke-width="1"/>
  <circle cx="460" cy="8" r="2.5" fill="{accent}"/>
</svg>
'''


def build_footer_svg(theme: str) -> str:
    is_dark = theme == "dark"
    bg = "#111113" if is_dark else "#fcfaf8"
    surface = "#1b1b1f" if is_dark else "#ffffff"
    border = "#363332" if is_dark else "#e5dcd3"
    text_primary = "#ffffff" if is_dark else "#211c19"
    text_muted = "#c3bfbb" if is_dark else "#72655b"
    accent = "#ff9a52" if is_dark else "#b94b16"
    grid = "#78543c" if is_dark else "#b9825c"

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="920" height="92" viewBox="0 0 920 92" role="img" aria-label="Great things start with a conversation — Louis Emmanuel Ojahan Hutapea">
  <defs>
    <clipPath id="ftClip">
      <rect x="1" y="1" width="918" height="90" rx="12"/>
    </clipPath>
    <pattern id="ftGrid" width="24" height="24" patternUnits="userSpaceOnUse">
      <path d="M 24 0 L 0 0 0 24" fill="none" stroke="{grid}" stroke-opacity="0.10" stroke-width="1"/>
    </pattern>
  </defs>
  <style>
    .sans {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'Inter', Helvetica, Arial, sans-serif; }}
    .mono {{ font-family: 'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; }}
  </style>
  <g clip-path="url(#ftClip)">
    <rect x="0" y="0" width="920" height="92" fill="{bg}"/>
    <rect x="0" y="0" width="920" height="92" fill="url(#ftGrid)"/>
    <text x="460" y="42" text-anchor="middle" class="sans" font-size="16" font-weight="600" fill="{text_primary}">
      Great things start <tspan fill="{accent}">with a conversation.</tspan>
    </text>
    <text x="460" y="66" text-anchor="middle" class="mono" font-size="11" fill="{text_muted}">
      Louis Emmanuel Ojahan Hutapea · Built with care &amp; curiosity.
    </text>
  </g>
  <rect x="1" y="1" width="918" height="90" rx="12" fill="none" stroke="{border}" stroke-width="1.2"/>
</svg>
'''


def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)
    avatar_path = SOURCE / "profile-avatar.jpg"
    usk_path = SOURCE / "usk-logo.png"

    if not avatar_path.exists():
        raise FileNotFoundError(f"Missing avatar source: {avatar_path}")
    if not usk_path.exists():
        raise FileNotFoundError(f"Missing USK logo source: {usk_path}")

    avatar_uri = encode_jpeg_square(avatar_path, size=260, quality=86)
    usk_uri = encode_png_rgba(usk_path, size=72)

    for theme in ("dark", "light"):
        (ASSETS / f"hero-{theme}.svg").write_text(
            build_hero_svg(theme, avatar_uri, usk_uri), encoding="utf-8"
        )
        (ASSETS / f"divider-{theme}.svg").write_text(
            build_divider_svg(theme), encoding="utf-8"
        )
        (ASSETS / f"footer-{theme}.svg").write_text(
            build_footer_svg(theme), encoding="utf-8"
        )

    print("Generated hero-dark.svg, hero-light.svg, divider-*, footer-* successfully.")
    for name in ("hero-dark.svg", "hero-light.svg", "divider-dark.svg", "footer-dark.svg"):
        p = ASSETS / name
        print(f"  {name}: {p.stat().st_size:,} bytes")


if __name__ == "__main__":
    main()
