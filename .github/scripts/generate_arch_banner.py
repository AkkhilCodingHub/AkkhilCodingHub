#!/usr/bin/env python3
"""Generate a seasonal 'I USE ARCH BTW' SVG banner for the GitHub profile."""

from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo


def get_season(month: int) -> str:
    if month in (12, 1, 2):
        return "winter"
    if month in (3, 4, 5):
        return "spring"
    if month in (6, 7, 8):
        return "summer"
    return "autumn"


def winter_decor() -> str:
    # Snowflakes + Christmas hat tilted on the top-left of the text
    snowflakes = "".join(
        f'<circle cx="{x}" cy="{y}" r="{r}" fill="#FFFFFF" opacity="{op}"/>'
        for x, y, r, op in [
            (70, 22, 2.5, 0.8), (130, 75, 2, 0.6), (195, 18, 3, 0.7),
            (270, 82, 2, 0.5), (340, 15, 2.5, 0.7), (520, 16, 2.5, 0.7),
            (610, 80, 2, 0.6), (690, 22, 3, 0.8), (760, 72, 2.5, 0.7),
            (815, 30, 2, 0.6), (45, 65, 2, 0.5), (440, 85, 2, 0.5),
        ]
    )
    santa_hat = """
    <g transform="translate(152, 8) rotate(-14)">
      <!-- Red hat body -->
      <path d="M 10 34 C 14 10, 34 2, 48 14 C 54 19, 56 26, 52 34 Z" fill="#D90429"/>
      <!-- Shadow fold -->
      <path d="M 32 7 C 40 8, 48 16, 50 32 L 42 32 C 41 20, 36 12, 32 7 Z" fill="#A4061F" opacity="0.6"/>
      <!-- White pom-pom -->
      <circle cx="51" cy="14" r="6.5" fill="#FFFFFF"/>
      <!-- Fluffy white trim -->
      <rect x="6" y="31" width="48" height="10" rx="5" fill="#FFFFFF"/>
    </g>
    """
    return snowflakes + santa_hat


def spring_decor() -> str:
    # Pink rose theme: soft blossoms and floating rose petals
    petals = "".join(
        f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}" opacity="{op}" transform="rotate({rot} {x} {y})"/>'
        for x, y, rx, ry, c, op, rot in [
            (95, 25, 7, 4, "#FF85A1", 0.85, 25),
            (165, 78, 6, 3.5, "#FFB3C6", 0.75, -30),
            (255, 18, 5, 3, "#FF7096", 0.7, 45),
            (610, 20, 6, 3.5, "#FFB3C6", 0.75, -20),
            (700, 78, 7, 4, "#FF85A1", 0.85, 35),
            (785, 28, 5, 3, "#FFC2D1", 0.8, -45),
            (410, 14, 5, 3, "#FFB3C6", 0.65, 15),
        ]
    )
    roses = """
    <g transform="translate(82, 44)">
      <circle cx="0" cy="0" r="14" fill="#FF477E" opacity="0.9"/>
      <circle cx="-4" cy="-3" r="9" fill="#FF7096"/>
      <circle cx="4" cy="-2" r="8" fill="#FF85A1"/>
      <circle cx="0" cy="3" r="6" fill="#FFB3C6"/>
      <path d="M 10 8 Q 20 14 24 6 Q 16 2 10 8 Z" fill="#52B788"/>
    </g>
    <g transform="translate(772, 48)">
      <circle cx="0" cy="0" r="14" fill="#FF477E" opacity="0.9"/>
      <circle cx="-4" cy="-3" r="9" fill="#FF7096"/>
      <circle cx="4" cy="-2" r="8" fill="#FF85A1"/>
      <circle cx="0" cy="3" r="6" fill="#FFB3C6"/>
      <path d="M -10 8 Q -20 14 -24 6 Q -16 2 -10 8 Z" fill="#52B788"/>
    </g>
    """
    return petals + roses


def summer_decor() -> str:
    # Beach theme: glowing sun, ocean wave, and sandy shore
    return """
    <!-- Sun -->
    <circle cx="775" cy="30" r="20" fill="#FFD166"/>
    <circle cx="775" cy="30" r="27" fill="#FFD166" opacity="0.25"/>
    <!-- Palm silhouette on left -->
    <path d="M 72 95 Q 82 60 76 36" stroke="#1D3557" stroke-width="5" fill="none" stroke-linecap="round"/>
    <path d="M 76 36 Q 52 26 42 40 Q 60 36 76 36 Z" fill="#2A9D8F"/>
    <path d="M 76 36 Q 66 14 82 12 Q 80 26 76 36 Z" fill="#2A9D8F"/>
    <path d="M 76 36 Q 100 22 108 38 Q 90 34 76 36 Z" fill="#2A9D8F"/>
    <!-- Ocean wave & sand -->
    <path d="M 0 80 Q 140 68 280 80 T 560 80 T 854 78 L 854 96 L 0 96 Z" fill="#00B4D8" opacity="0.55"/>
    <path d="M 0 87 Q 200 80 420 88 T 854 85 L 854 96 L 0 96 Z" fill="#F4D35E" opacity="0.85"/>
    """


def autumn_decor() -> str:
    # Forest theme: pine silhouettes + falling autumn leaves
    trees = """
    <g fill="#1B4332" opacity="0.85">
      <polygon points="55,96 75,38 95,96"/>
      <polygon points="88,96 112,26 136,96"/>
      <polygon points="730,96 752,32 774,96"/>
      <polygon points="764,96 790,22 816,96"/>
    </g>
    """
    leaves = "".join(
        f'<ellipse cx="{x}" cy="{y}" rx="6" ry="3.5" fill="{c}" opacity="0.85" transform="rotate({rot} {x} {y})"/>'
        for x, y, c, rot in [
            (170, 22, "#E76F51", 25),
            (250, 76, "#F4A261", -35),
            (360, 16, "#E9C46A", 40),
            (540, 18, "#E76F51", -20),
            (635, 78, "#F4A261", 30),
            (695, 24, "#E9C46A", -40),
        ]
    )
    return trees + leaves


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
  <text x="427" y="57" text-anchor="middle" fill="#FFFFFF" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif" font-size="44" font-weight="900" letter-spacing="3">
    I USE ARCH BTW
  </text>
  <text x="427" y="81" text-anchor="middle" fill="#FFFFFF" opacity="0.82" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif" font-size="11" font-weight="600" letter-spacing="2">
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
