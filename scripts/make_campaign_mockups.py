"""Draw the two boss-fight mockups for docs/design/campaign.md.

Uses only the game's own sprites plus plain shapes. Run from the repo root:
    python scripts/make_campaign_mockups.py
"""
import math
from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
IMG = ROOT / "assets" / "images"
OUT = ROOT / "docs" / "design" / "img"
W, H = 1200, 675
BG = (34, 38, 46)
GROUND = (46, 52, 62)


def frame(path: str, col: int, row: int, size: int, scale: int) -> Image.Image:
    sheet = Image.open(IMG / path).convert("RGBA")
    f = sheet.crop((col * size, row * size, (col + 1) * size, (row + 1) * size))
    return f.resize((size * scale, size * scale), Image.NEAREST)


def paste_center(canvas: Image.Image, spr: Image.Image, x: int, y: int) -> None:
    canvas.alpha_composite(spr, (x - spr.width // 2, y - spr.height // 2))


def base(title: str, note: str) -> tuple[Image.Image, ImageDraw.ImageDraw]:
    canvas = Image.new("RGBA", (W, H), BG)
    d = ImageDraw.Draw(canvas)
    d.rectangle((40, 70, W - 40, H - 40), fill=GROUND, outline=(90, 100, 115), width=3)
    d.text((40, 20), title, fill=(235, 235, 240))
    d.text((40, 42), note, fill=(160, 170, 185))
    return canvas, d


def pattern_mockup() -> None:
    canvas, d = base(
        "Option 1: pattern phase (mockup)",
        "Boss locks the arena ring; leader dodges telegraphed shots for ~8 s; squad is frozen and safe.",
    )
    cx, cy = W // 2, 330
    # Arena ring
    d.ellipse((cx - 420, cy - 250, cx + 420, cy + 250), outline=(220, 90, 90), width=4)
    # Telegraph lanes (warning zones)
    warn = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    wd = ImageDraw.Draw(warn)
    for ang in (20, 80, 140, 200, 260, 320):
        a = math.radians(ang)
        wd.line((cx, cy, cx + 400 * math.cos(a), cy + 240 * math.sin(a)), fill=(240, 80, 60, 70), width=34)
    canvas.alpha_composite(warn)
    # Boss: centipede head, big, plus a few body segments
    for i in range(1, 5):
        paste_center(canvas, frame("robots/Centipede.png", 0, 8, 16, 7), cx - 70 * i, cy - 150 + 10 * i)
    paste_center(canvas, frame("robots/Centipede.png", 0, 0, 16, 11), cx, cy - 130)
    # Projectile rings (plain dots)
    for r, n, off in ((120, 14, 0.0), (190, 20, 0.15)):
        for k in range(n):
            a = 2 * math.pi * k / n + off
            x, y = cx + r * 1.55 * math.cos(a), cy + 20 + r * 0.9 * math.sin(a)
            d.ellipse((x - 7, y - 7, x + 7, y + 7), fill=(255, 190, 70), outline=(255, 240, 200))
    # Leader and frozen squad
    paste_center(canvas, frame("soliders/SquadLeader.png", 0, 0, 16, 5), cx + 40, cy + 170)
    for i, cls in enumerate(("Sniper", "Assault", "Grenadier")):
        sp = frame(f"soliders/{cls}-Class.png", 0, 0, 16, 4)
        paste_center(canvas, sp, 110 + 55 * i, H - 100)
        d.ellipse((110 + 55 * i - 28, H - 128, 110 + 55 * i + 28, H - 72), outline=(120, 190, 255), width=2)
    d.text((70, H - 62), "squad: frozen, invulnerable", fill=(120, 190, 255))
    d.text((cx - 150, 92), "BOSS HP  ############........", fill=(240, 120, 110))
    d.text((W - 330, H - 90), "phase timer 6.2 s", fill=(255, 220, 120))
    d.text((W - 330, H - 68), "then: boss stunned 5 s, 2x damage", fill=(160, 170, 185))
    canvas.convert("RGB").save(OUT / "boss-pattern-phase.png")


def timing_mockup() -> None:
    canvas, d = base(
        "Option 2: weak-point timing phase (mockup)",
        "Boss exposes a glowing weak point; leader lines up and fires on the beat. Squad classes widen the window.",
    )
    cx, cy = W // 2, 290
    # Boss body from segments, one glowing weak point
    for i in range(7):
        x = cx - 300 + 100 * i
        paste_center(canvas, frame("robots/Centipede.png", 0, 8, 16, 8), x, cy + int(30 * math.sin(i)))
    paste_center(canvas, frame("robots/Centipede.png", 0, 0, 16, 10), cx + 380, cy + 20)
    wx, wy = cx + 100, cy + int(30 * math.sin(4))
    d.ellipse((wx - 42, wy - 42, wx + 42, wy + 42), outline=(255, 235, 120), width=5)
    d.text((wx - 40, wy - 70), "WEAK POINT", fill=(255, 235, 120))
    # Leader aiming
    paste_center(canvas, frame("soliders/SquadLeader.png", 0, 3, 16, 5), 220, 520)
    d.line((250, 500, wx - 40, wy + 30), fill=(255, 235, 120), width=2)
    # Timing bar
    bx0, bx1, by = 330, 870, 560
    d.rectangle((bx0, by, bx1, by + 36), fill=(20, 24, 30), outline=(150, 160, 175), width=2)
    d.rectangle((600, by + 2, 700, by + 34), fill=(80, 170, 100))  # base window
    d.rectangle((560, by + 2, 600, by + 34), fill=(60, 120, 80))   # widened by squad
    d.rectangle((700, by + 2, 740, by + 34), fill=(60, 120, 80))
    d.rectangle((645, by - 8, 653, by + 44), fill=(255, 255, 255))  # moving marker
    d.text((bx0, by - 26), "click when the marker is in the green", fill=(200, 210, 220))
    for i, cls in enumerate(("Sniper", "Grenadier")):
        paste_center(canvas, frame(f"soliders/{cls}-Class.png", 0, 0, 16, 3), 930 + 55 * i, 578)
    d.text((910, 535), "+ window per class", fill=(120, 190, 255))
    d.text((cx - 150, 92), "BOSS HP  ############........", fill=(240, 120, 110))
    d.text((W - 340, 92), "hit 3 times in a row: phase ends", fill=(255, 220, 120))
    canvas.convert("RGB").save(OUT / "boss-timing-phase.png")


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    pattern_mockup()
    timing_mockup()
