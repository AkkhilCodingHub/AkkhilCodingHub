#!/usr/bin/env python3
"""Generate an animated seasonal 'I USE ARCH BTW' SVG banner for the GitHub profile."""

from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

# Anchor for the top-center of the 'H' in "I USE ARCH BTW"
# Using monospace at font-size=42, letter-spacing=3, centered at x=427, baseline y=62:
# char advance ~= 28.2px, index 9 ('H') center is at x ~= 496, cap top at y ~= 32.
H_X = 496
H_Y = 32


def get_season(month: int) -> str:
    if month in (12, 1, 2):
        return "winter"
    if month in (3, 4, 5):
        return "spring"
    if month in (6, 7, 8):
        return "summer"
    return "autumn"


def winter_decor() -> str:
    # Animated falling snowflakes
    flakes = [
        (65, 2.5, 0.85, "4.2s", "0s"),
        (135, 2.0, 0.65, "5.5s", "-1.2s"),
        (205, 3.0, 0.75, "4.8s", "-2.5s"),
        (285, 2.0, 0.55, "6.0s", "-0.8s"),
        (365, 2.5, 0.75, "4.5s", "-3.1s"),
        (450, 2.0, 0.60, "5.2s", "-1.7s"),
        (560, 2.5, 0.75, "4.6s", "-2.2s"),
        (635, 2.0, 0.65, "5.8s", "-0.5s"),
        (710, 3.0, 0.85, "4.3s", "-3.4s"),
        (785, 2.5, 0.70, "5.0s", "-1.9s"),
    ]
    snow_svg = "".join(
        f"""<circle cx="{x}" cy="-6" r="{r}" fill="#FFFFFF" opacity="{op}">
      <animateTransform attributeName="transform" type="translate" from="0 0" to="14 112" dur="{dur}" begin="{beg}" repeatCount="indefinite"/>
    </circle>"""
        for x, r, op, dur, beg in flakes
    )
    # Christmas hat perched right on the 'H' of ARCH, gently bobbing
    santa_hat = f"""
    <g transform="translate({H_X - 20}, {H_Y - 26})">
      <g>
        <animateTransform attributeName="transform" type="rotate" values="-10 20 26; -4 20 26; -10 20 26" dur="2.8s" repeatCount="indefinite"/>
        <path d="M 6 24 C 10 4, 28 -2, 40 8 C 45 12, 46 18, 42 24 Z" fill="#D90429"/>
        <path d="M 25 3 C 32 4, 38 11, 40 23 L 33 23 C 32 14, 28 7, 25 3 Z" fill="#A4061F" opacity="0.65"/>
        <circle cx="42" cy="9" r="5" fill="#FFFFFF"/>
        <rect x="2" y="21" width="40" height="8" rx="4" fill="#FFFFFF"/>
      </g>
    </g>
    """
    return snow_svg + santa_hat


def spring_decor() -> str:
    # Drifting pink rose petals
    petals = [
        (90, "#FF85A1", "5.0s", "0s"),
        (185, "#FFB3C6", "6.2s", "-1.5s"),
        (295, "#FF7096", "5.4s", "-2.8s"),
        (595, "#FFB3C6", "5.8s", "-0.9s"),
        (705, "#FF85A1", "4.9s", "-3.2s"),
        (790, "#FFC2D1", "6.0s", "-2.1s"),
    ]
    petal_svg = "".join(
        f"""<ellipse cx="{x}" cy="-8" rx="6" ry="3.5" fill="{col}" opacity="0.85">
      <animateTransform attributeName="transform" type="translate" values="0 0; 22 56; -10 112" dur="{dur}" begin="{beg}" repeatCount="indefinite"/>
    </ellipse>"""
        for x, col, dur, beg in petals
    )
    # Pink rose accessory perched on the 'H' of ARCH
    rose_on_h = f"""
    <g transform="translate({H_X}, {H_Y - 6})">
      <g>
        <animateTransform attributeName="transform" type="scale" values="1; 1.08; 1" dur="3s" repeatCount="indefinite"/>
        <path d="M 8 4 Q 18 9 22 1 Q 14 -3 8 4 Z" fill="#52B788"/>
        <path d="M -8 4 Q -18 9 -22 1 Q -14 -3 -8 4 Z" fill="#52B788"/>
        <circle cx="0" cy="0" r="11" fill="#FF477E"/>
        <circle cx="-3" cy="-2" r="7" fill="#FF7096"/>
        <circle cx="3" cy="-1" r="6" fill="#FF85A1"/>
        <circle cx="0" cy="2" r="4" fill="#FFB3C6"/>
      </g>
    </g>
    """
    return petal_svg + rose_on_h


def summer_decor() -> str:
    # Pulsing sun + swaying palm + animated ocean wave + sunglasses on 'H'
    return f"""
    <!-- Sun with pulsing glow -->
    <circle cx="778" cy="30" r="24" fill="#FFD166" opacity="0.28">
      <animate attributeName="r" values="22;29;22" dur="3.2s" repeatCount="indefinite"/>
    </circle>
    <circle cx="778" cy="30" r="18" fill="#FFD166"/>
    <!-- Palm on left -->
    <path d="M 70 96 Q 80 60 74 36" stroke="#1D3557" stroke-width="5" fill="none" stroke-linecap="round"/>
    <path d="M 74 36 Q 50 26 40 40 Q 58 36 74 36 Z" fill="#2A9D8F"/>
    <path d="M 74 36 Q 64 14 80 12 Q 78 26 74 36 Z" fill="#2A9D8F"/>
    <path d="M 74 36 Q 98 22 106 38 Q 88 34 74 36 Z" fill="#2A9D8F"/>
    <!-- Animated ocean wave -->
    <path d="M -60 80 Q 40 70 140 80 T 340 80 T 540 80 T 740 80 T 940 80 L 940 98 L -60 98 Z" fill="#00B4D8" opacity="0.55">
      <animateTransform attributeName="transform" type="translate" values="0 0; -40 0; 0 0" dur="4s" repeatCount="indefinite"/>
    </path>
    <path d="M 0 88 Q 200 81 420 89 T 854 86 L 854 98 L 0 98 Z" fill="#F4D35E" opacity="0.88"/>
    <!-- Beach sunglasses perched on the 'H' of ARCH -->
    <g transform="translate({H_X - 18}, {H_Y - 7})">
      <g>
        <animateTransform attributeName="transform" type="translate" values="0 0; 0 -2; 0 0" dur="2.6s" repeatCount="indefinite"/>
        <rect x="0" y="0" width="15" height="10" rx="3" fill="#0B2447" stroke="#FFD166" stroke-width="1.8"/>
        <rect x="21" y="0" width="15" height="10" rx="3" fill="#0B2447" stroke="#FFD166" stroke-width="1.8"/>
        <line x1="15" y1="4" x2="21" y2="4" stroke="#FFD166" stroke-width="2"/>
      </g>
    </g>
    """


def autumn_decor() -> str:
    # Pine forest silhouettes + animated falling leaves + autumn leaf on 'H'
    trees = """
    <g fill="#1B4332" opacity="0.9">
      <polygon points="52,96 72,38 92,96"/>
      <polygon points="86,96 110,26 134,96"/>
      <polygon points="728,96 750,32 772,96"/>
      <polygon points="762,96 788,22 814,96"/>
    </g>
    """
    leaves = [
        (165, "#E76F51", "5.2s", "0s"),
        (255, "#F4A261", "6.0s", "-1.4s"),
        (360, "#E9C46A", "4.8s", "-2.7s"),
        (560, "#E76F51", "5.5s", "-0.6s"),
        (650, "#F4A261", "6.2s", "-3.1s"),
        (715, "#E9C46A", "5.0s", "-1.9s"),
    ]
    leaf_svg = "".join(
        f"""<ellipse cx="{x}" cy="-8" rx="6" ry="3.5" fill="{col}" opacity="0.88">
      <animateTransform attributeName="transform" type="translate" values="0 0; -18 55; 12 112" dur="{dur}" begin="{beg}" repeatCount="indefinite"/>
    </ellipse>"""
        for x, col, dur, beg in leaves
    )
    leaf_on_h = f"""
    <g transform="translate({H_X}, {H_Y - 6})">
      <g>
        <animateTransform attributeName="transform" type="rotate" values="-12 0 0; 10 0 0; -12 0 0" dur="3.4s" repeatCount="indefinite"/>
        <path d="M 0 -11 L 4 -4 L 11 -5 L 6 1 L 9 8 L 0 5 L -9 8 L -6 1 L -11 -5 L -4 -4 Z" fill="#E76F51"/>
        <line x1="0" y1="5" x2="0" y2="11" stroke="#F4A261" stroke-width="1.8"/>
      </g>
    </g>
    """
    return trees + leaf_svg + leaf_on_h


THEMES = {
    "winter": ("#0B2447", "#19376D", "❄️ WINTER EDITION", winter_decor),
    "spring": ("#4A154B", "#9D174D", "🌸 SPRING ROSE EDITION", spring_decor),
    "summer": ("#023E8A", "#0077B6", "🏖️ SUMMER BEACH EDITION", summer_decor),
    "autumn": ("#1B4332", "#2D6A4F", "🌲 AUTUMN FOREST EDITION", autumn_decor),
}


def build_svg(season: str) -> str:
    c1, c2, badge_label, decor_fn = THEMES[season]
    decor = decor_fn()
    return f"""<svg width="854" height="96" viewBox="0 0 854 96" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="I USE ARCH BTW">
  <defs>
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{c1}"/>
      <stop offset="100%" stop-color="{c2}"/>
    </linearGradient>
  </defs>
  <rect width="854" height="96" rx="14" fill="url(#bg)"/>
  {decor}
  <text x="427" y="62" text-anchor="middle" fill="#FFFFFF" font-family="'Fira Code','DejaVu Sans Mono','Liberation Mono',monospace" font-size="42" font-weight="900" letter-spacing="3">
    I USE ARCH BTW
  </text>
  <text x="427" y="84" text-anchor="middle" fill="#FFFFFF" opacity="0.85" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif" font-size="11" font-weight="600" letter-spacing="2">
    {badge_label}
  </text>
</svg>
"""


def main() -> None:
    now = datetime.now(ZoneInfo("Asia/Kolkata"))
    season = get_season(now.month)
    out_path = Path(__file__).resolve().parents[2] / "arch-banner.svg"
    out_path.write_text(build_svg(season), encoding="utf-8")
    print(f"Generated {out_path} for season={season} ({now.strftime('%Y-%m-%d')})")


if __name__ == "__main__":
    main()
