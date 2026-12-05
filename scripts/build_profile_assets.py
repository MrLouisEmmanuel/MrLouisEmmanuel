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
BADGES_DIR = ASSETS / "badges"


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


def build_badge_svg(
    *,
    width: int,
    label: str,
    bg_fill: str,
    text_color: str,
    icon_svg: str,
    icon_x: float = 12,
    icon_y: float = 8,
    icon_size: float = 16,
    text_x: float = 36,
    defs_extra: str = "",
    border_color: str = "rgba(255,255,255,0.12)",
) -> str:
    safe_label = label.replace("&", "&amp;")
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="32" viewBox="0 0 {width} 32" role="img" aria-label="{safe_label}">
  <title>{safe_label}</title>
  <defs>{defs_extra}</defs>
  <rect x="0.5" y="0.5" width="{width - 1}" height="31" rx="6" fill="{bg_fill}" stroke="{border_color}" stroke-width="1"/>
  <svg x="{icon_x:g}" y="{icon_y:g}" width="{icon_size:g}" height="{icon_size:g}" viewBox="0 0 24 24" preserveAspectRatio="xMidYMid meet">
    {icon_svg}
  </svg>
  <text x="{text_x:g}" y="20" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Inter', Helvetica, Arial, sans-serif" font-size="11.2" font-weight="700" letter-spacing="0.85" fill="{text_color}">{safe_label}</text>
</svg>
'''


def build_social_badges() -> list[Path]:
    BADGES_DIR.mkdir(parents=True, exist_ok=True)

    # 1. Portfolio Website — signature warm amber (#ff9a52) with crisp dark globe mark
    globe_icon = (
        '<circle cx="12" cy="12" r="9.5" fill="none" stroke="#111113" stroke-width="2"/>'
        '<ellipse cx="12" cy="12" rx="4.2" ry="9.5" fill="none" stroke="#111113" stroke-width="1.8"/>'
        '<line x1="2.8" y1="9" x2="21.2" y2="9" stroke="#111113" stroke-width="1.7"/>'
        '<line x1="2.8" y1="15" x2="21.2" y2="15" stroke="#111113" stroke-width="1.7"/>'
    )

    # 2. LinkedIn — official LinkedIn Blue (#0A66C2) with official white "in" icon
    linkedin_icon = (
        '<path fill="#ffffff" d="M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433a2.062 2.062 0 1 1 0-4.125 2.062 2.062 0 0 1 0 4.125zM7.119 20.452H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z"/>'
    )

    # 3. Instagram — official Instagram vibrant gradient with official white camera icon
    ig_grad = (
        '<linearGradient id="igGrad" x1="0%" y1="100%" x2="100%" y2="0%">'
        '<stop offset="0%" stop-color="#F58529"/>'
        '<stop offset="38%" stop-color="#DD2A7B"/>'
        '<stop offset="75%" stop-color="#8134AF"/>'
        '<stop offset="100%" stop-color="#515BD4"/>'
        '</linearGradient>'
    )
    instagram_icon = (
        '<path fill="#ffffff" d="M7.0301.084c-1.2768.0602-2.1487.264-2.911.5634-.7888.3075-1.4575.72-2.1228 1.3877-.6652.6677-1.075 1.3368-1.3802 2.127-.2954.7638-.4956 1.6365-.552 2.914-.0564 1.2775-.0689 1.6882-.0626 4.947.0062 3.2586.0206 3.6671.0825 4.9473.061 1.2765.264 2.1482.5635 2.9107.308.7889.72 1.4573 1.388 2.1228.6679.6655 1.3365 1.0743 2.1285 1.38.7632.295 1.6361.4961 2.9134.552 1.2773.056 1.6884.069 4.9462.0627 3.2578-.0062 3.668-.0207 4.9478-.0814 1.28-.0607 2.147-.2652 2.9098-.5633.7889-.3086 1.4578-.72 2.1228-1.3881.665-.6682 1.0745-1.3378 1.3795-2.1284.2957-.7632.4966-1.636.552-2.9124.056-1.2809.0692-1.6898.063-4.948-.0063-3.2583-.021-3.6668-.0817-4.9465-.0607-1.2797-.264-2.1487-.5633-2.9117-.3084-.7889-.72-1.4568-1.3876-2.1228C21.2982 1.33 20.628.9208 19.8378.6165 19.074.321 18.2017.1197 16.9244.0645 15.6471.0093 15.236-.005 11.977.0014 8.718.0076 8.31.0215 7.0301.0839m.1402 21.6932c-1.17-.0509-1.8053-.2453-2.2287-.408-.5606-.216-.96-.4771-1.3819-.895-.422-.4178-.6811-.8186-.9-1.378-.1644-.4234-.3624-1.058-.4171-2.228-.0595-1.2645-.072-1.6442-.079-4.848-.007-3.2037.0053-3.583.0607-4.848.05-1.169.2456-1.805.408-2.2282.216-.5613.4762-.96.895-1.3816.4188-.4217.8184-.6814 1.3783-.9003.423-.1651 1.0575-.3614 2.227-.4171 1.2655-.06 1.6447-.072 4.848-.079 3.2033-.007 3.5835.005 4.8495.0608 1.169.0508 1.8053.2445 2.228.408.5608.216.96.4754 1.3816.895.4217.4194.6816.8176.9005 1.3787.1653.4217.3617 1.056.4169 2.2263.0602 1.2655.0739 1.645.0796 4.848.0058 3.203-.0055 3.5834-.061 4.848-.051 1.17-.245 1.8055-.408 2.2294-.216.5604-.4763.96-.8954 1.3814-.419.4215-.8181.6811-1.3783.9-.4224.1649-1.0577.3617-2.2262.4174-1.2656.0595-1.6448.072-4.8493.079-3.2045.007-3.5825-.006-4.848-.0608M16.953 5.5864A1.44 1.44 0 1 0 18.39 4.144a1.44 1.44 0 0 0-1.437 1.4424M5.8385 12.012c.0067 3.4032 2.7706 6.1557 6.173 6.1493 3.4026-.0065 6.157-2.7701 6.1506-6.1733-.0065-3.4032-2.771-6.1565-6.174-6.1498-3.403.0067-6.156 2.771-6.1496 6.1738M8 12.0077a4 4 0 1 1 4.008 3.9921A3.9996 3.9996 0 0 1 8 12.0077"/>'
    )

    # 4. Credly — official Credly Orange (#FF6B00) with official white Credly script mark
    credly_icon = (
        '<path fill="#ffffff" d="M23.8 13.154a.299.299 0 0 0-.101-.024.407.407 0 0 0-.202.048c-.06.028-.092.08-.127.136-.087.128-.15.268-.226.4-.107.187-.246.351-.38.515-.135.156-.286.291-.424.44-.028.027-.072.043-.107.027-.028-.016-.036-.056-.032-.088.04-.38.075-.763.123-1.138.02-.172.043-.336.063-.512.028-.247.056-.487.087-.735l.234-1.824c.02-.128.032-.372-.135-.52a.446.446 0 0 0-.233-.116.46.46 0 0 0-.254.06c-.226.16-.297.504-.365.76-.142.603-.178 1.241-.471 1.804a1.772 1.772 0 0 1-.202.316.668.668 0 0 1-.186.18.332.332 0 0 1-.246.051.365.365 0 0 1-.238-.207.871.871 0 0 1-.063-.324 4.499 4.499 0 0 1 .24-1.585c.045-.132.089-.252.104-.383.028-.156.028-.38-.114-.516-.131-.128-.337-.18-.504-.128-.194.056-.31.244-.372.392-.198.463-.25.95-.317 1.446-.044.327-.127.64-.293.926a2.717 2.717 0 0 1-.603.72c-.118.087-.222.123-.328.107a.376.376 0 0 1-.278-.208.875.875 0 0 1-.095-.315 3.361 3.361 0 0 1-.036-.616c.004-.223 0-.44.044-.658.075-.39.678-1.937.808-2.345.135-.407.262-.823.353-1.246.08-.38.123-.767.11-1.15-.007-.277-.07-.576-.288-.736a.611.611 0 0 0-.603-.048.968.968 0 0 0-.455.428 2.53 2.53 0 0 0-.226.59 12.01 12.01 0 0 0-.266 1.29c-.071.429-.138.848-.206 1.268-.06.355-.206 1.614-.261 1.88-.06.272-.175.54-.301.787-.131.268-.258.536-.408.791a.694.694 0 0 1-.175.224c-.08.06-.182.088-.27.048-.102-.048-.146-.176-.166-.292-.075-.435-.012-.875.072-1.302.083-.431.44-2.4.519-2.851.099-.532.24-1.05.285-1.59.028-.388.09-.88-.202-1.187-.115-.136-.31-.16-.44-.136-.174.036-.31.176-.388.296-.1.128-.186.28-.258.467-.115.284-.186.615-.261.91l-.032.129c-.083.383-.143.77-.186 1.162a16.95 16.948 0 0 0-.06.632c-.008.1-.016.203-.027.307 0 .08.007.168-.028.244a.304.304 0 0 1-.052.068c-.08.072-.202.06-.31.056-.557-.016-1.045.3-1.35.755-.18.252-.281.542-.39.834-.01.048-.034.1-.054.152-.051.143-.13.327-.222.511a3.037 3.037 0 0 1-.317.46 3.285 3.285 0 0 1-.384.41 1.123 1.123 0 0 1-.515.26c-.174.04-.384-.043-.543-.203a.916.916 0 0 1-.206-.54c-.004-.055-.004-.115.028-.163.05-.068.146-.072.23-.076a1.623 1.623 0 0 0 1.375-1.015c.138-.34.178-.698.122-1.046a1.193 1.193 0 0 0-.19-.48.9.9 0 0 0-.396-.323c-.293-.14-.658-.127-1.01.004-.575.232-.951.74-1.134 1.562l-.02.088c-.114.487-.23 1-.582 1.354-.127.12-.261.163-.368.143-.044-.004-.08-.04-.103-.075-.096-.16.003-.532.15-1a4.1 4.1 0 0 0 .1-.366.925.925 0 0 0-.108-.495.783.783 0 0 0-.372-.324c-.143-.064-.31-.06-.468-.06h-.047c-.044 0-.103 0-.151-.012a.215.215 0 0 1-.147-.127.485.485 0 0 1 .016-.232c.004-.02.012-.048.016-.072a.368.368 0 0 0-.162-.412.509.509 0 0 0-.468-.036.768.768 0 0 0-.364.348.769.769 0 0 0-.103.48c.04.13.07.32.043.475-.055.28-.222.51-.384.74-.04.05-.072.106-.107.16a4.96 4.96 0 0 1-.706.825c-.372.335-.804.575-1.232.67-.745.165-1.506-.06-1.91-.734-.222-.38-.32-.827-.348-1.266a5.425 5.425 0 0 1 .424-2.516c.328-.76.816-1.52 1.715-1.614.353-.04.753.083.912.4.115.23.075.506 0 .75-.072.244-.175.49-.18.75-.003.26.124.54.37.616.238.072.495-.08.634-.29.138-.21.186-.46.245-.704a6.282 6.281 0 0 1 .662-1.634c.139-.236.297-.488.254-.76a.543.543 0 0 0-.373-.415.543.543 0 0 0-.535.144c-.134.148-.206.371-.387.43-.17.06-.35-.055-.507-.134-.6-.32-1.336-.312-1.963-.048-.634.25-1.146.735-1.526 1.294C.462 8.53.098 9.508.022 10.48c-.027.34-.031.695 0 1.038.036.46.1.854.214 1.206.139.423.317.79.547 1.094.266.34.587.6.94.747.372.148.784.22 1.192.208a3.172 3.172 0 0 0 1.177-.283 4.29 4.29 0 0 0 1.026-.68c.309-.26.594-.559.84-.89.162-.224.309-.46.44-.708a4.83 4.83 0 0 0 .178-.383c.044-.104.087-.215.202-.26.056-.043.15-.02.202.013.064.04.115.075.135.135.048.116.02.232-.004.332v.012c-.028.1-.055.203-.091.303-.14.424-.238.811-.16 1.195.045.207.128.387.25.527a.84.84 0 0 0 .504.264c.246.04.51-.028.725-.132.143-.068.278-.156.397-.26.06-.06.122-.12.174-.184.044-.06.087-.147.178-.143a.15.15 0 0 1 .107.064c.028.031.04.071.06.115.23.52.776.84 1.335.84h.07c.27 0 .556-.093.79-.22.27-.14.48-.348.7-.552.02-.016.045-.04.073-.044.035-.008.07.012.099.044a.26.26 0 0 1 .047.1c.135.34.46.6.824.66a1.1 1.1 0 0 0 .99-.356c.056-.06.104-.128.167-.176.064-.044.15-.076.222-.044.107.04.135.164.182.268.107.235.357.371.615.375.289 0 .554-.148.764-.34.195-.183.353-.399.516-.61a.328.328 0 0 1 .106-.096c.04-.024.096-.028.13 0 .033.024.045.06.06.091.163.4.587.652 1.01.648.417-.004.809-.224 1.103-.516.095-.092.194-.2.32-.21.14-.017.207.114.254.22.072.142.115.238.25.338.158.116.36.152.547.1.17-.04.34-.156.47-.316.072-.088.112-.204.19-.284.092-.087.132.028.136.1.016.116.016.236.008.352-.016.236-.052.471-.08.703-.011.068-.02.136-.063.188-.06.068-.166.08-.253.064a2.898 2.898 0 0 0-.321-.028l-.14-.016c-.201-.012-.4-.036-.61-.044h-.185c-.404 0-.733.048-1.03.16-.48.187-.852.57-1.003 1.018a1.305 1.305 0 0 0-.052.64c.04.203.13.403.282.587.265.315.68.515 1.149.543.408.02.852-.064 1.292-.26.848-.367 1.482-1.094 1.696-1.95 0-.02.01-.039.023-.043.298-.104.57-.248.813-.428.245-.187.467-.399.65-.643.09-.12.174-.243.253-.37.07-.125.13-.257.202-.38a.906.906 0 0 0 .13-.316.411.411 0 0 0-.05-.328.257.257 0 0 0-.135-.124m-13.68-1.63c.017-.071.045-.14.06-.206a1.9 1.9 0 0 1 .262-.504c.04-.048.08-.1.135-.136a.246.246 0 0 1 .186-.048c.107.02.183.128.202.236.032.18-.04.396-.114.555a1.097 1.097 0 0 1-.31.415c-.06.044-.114.088-.178.116-.028.008-.063.028-.115.028h-.016c-.055 0-.114-.028-.126-.088a.827.827 0 0 1 .015-.367m4.308-.184c-.004.072-.024.148-.028.223a4.91 4.91 0 0 0 0 .779c.012.152.047.3-.016.444a1.069 1.069 0 0 1-.567.643.555.555 0 0 1-.245.056c-.02 0-.04-.004-.06-.004-.12 0-.214-.092-.265-.18a.871.871 0 0 1-.1-.272 2.129 2.129 0 0 1 .072-1.122c.08-.22.202-.435.38-.594a.874.874 0 0 1 .563-.24.31.31 0 0 1 .206.064c.04.044.06.104.056.164a.05.05 0 0 1 .004.04m6.43 4.653c-.015.044-.06.104-.08.14-.042.08-.102.163-.161.235a2.562 2.562 0 0 1-.317.304c-.238.18-.503.311-.777.387a2.025 2.025 0 0 1-.487.072h-.04a.795.795 0 0 1-.515-.18.433.433 0 0 1-.158-.25.537.537 0 0 1 .047-.305.776.776 0 0 1 .38-.383c.326-.16.682-.176 1.019-.16.139.004.265.012.4.02.107.004.218.012.325.024.056 0 .115.004.17.012.044.004.092-.004.135.008.06.004.068.036.06.076"/>'
    )

    # 5. Dicoding — official Dicoding Dark Navy (#2D3E50) + iconic white "g" circle emblem with turquoise accent
    dicoding_icon = (
        '<circle cx="12" cy="12" r="11" fill="#1e2b38" stroke="#40C1AC" stroke-width="1.4"/>'
        '<path fill="none" stroke="#ffffff" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" '
        'd="M16.2 9.4A4.2 4.2 0 1 0 16.2 12.2M16.2 6.8v7.6c0 2.6-1.9 4.2-4.4 4.2-1.7 0-3.1-.7-3.9-1.9"/>'
    )

    specs = [
        (
            "portfolio.svg",
            build_badge_svg(
                width=182,
                label="PORTFOLIO WEBSITE",
                bg_fill="#ff9a52",
                text_color="#111113",
                icon_svg=globe_icon,
                icon_x=11,
                icon_y=8,
                icon_size=16,
                text_x=34,
                border_color="rgba(17,17,19,0.16)",
            ),
        ),
        (
            "linkedin.svg",
            build_badge_svg(
                width=108,
                label="LINKEDIN",
                bg_fill="#0A66C2",
                text_color="#ffffff",
                icon_svg=linkedin_icon,
                icon_x=11,
                icon_y=8,
                icon_size=16,
                text_x=34,
            ),
        ),
        (
            "instagram.svg",
            build_badge_svg(
                width=124,
                label="INSTAGRAM",
                bg_fill="url(#igGrad)",
                text_color="#ffffff",
                icon_svg=instagram_icon,
                icon_x=11,
                icon_y=8,
                icon_size=16,
                text_x=34,
                defs_extra=ig_grad,
            ),
        ),
        (
            "credly.svg",
            build_badge_svg(
                width=192,
                label="CREDLY BADGES (29+)",
                bg_fill="#FF6B00",
                text_color="#ffffff",
                icon_svg=credly_icon,
                icon_x=10,
                icon_y=6,
                icon_size=20,
                text_x=35,
            ),
        ),
        (
            "dicoding.svg",
            build_badge_svg(
                width=166,
                label="DICODING PROFILE",
                bg_fill="#2D3E50",
                text_color="#ffffff",
                icon_svg=dicoding_icon,
                icon_x=10,
                icon_y=7,
                icon_size=18,
                text_x=34,
                border_color="#40C1AC",
            ),
        ),
    ]

    written: list[Path] = []
    for fname, content in specs:
        p = BADGES_DIR / fname
        p.write_text(content, encoding="utf-8")
        written.append(p)
    return written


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
        (ASSETS / f"footer-{theme}.svg").write_text(
            build_footer_svg(theme), encoding="utf-8"
        )

    badges = build_social_badges()

    print("Generated hero-*, footer-*, and social badge SVGs successfully.")
    for name in ("hero-dark.svg", "hero-light.svg", "footer-dark.svg"):
        p = ASSETS / name
        print(f"  {name}: {p.stat().st_size:,} bytes")
    for p in badges:
        print(f"  badges/{p.name}: {p.stat().st_size:,} bytes")


if __name__ == "__main__":
    main()
