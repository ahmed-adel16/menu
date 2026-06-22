#!/usr/bin/env python3
"""Generate Negresco Café branded QR codes for the digital menu."""

from __future__ import annotations

from pathlib import Path

import qrcode
from PIL import Image, ImageDraw, ImageFilter
from qrcode.constants import ERROR_CORRECT_H
from qrcode.image.styledpil import StyledPilImage
from qrcode.image.styles.colormasks import RadialGradiantColorMask
from qrcode.image.styles.moduledrawers import RoundedModuleDrawer

ROOT = Path(__file__).resolve().parent.parent
QR_DIR = ROOT / "qr"
URL_FILE = QR_DIR / "MENU_URL.txt"
LOGO = ROOT / "logo" / "square_logo.jpg"

BG = (245, 251, 254)
FG = (45, 106, 143)
FG_LIGHT = (74, 159, 212)
ACCENT = (137, 207, 240)
DEEP = (30, 77, 107)
WHITE = (255, 255, 255)


def read_menu_url() -> str:
    text = URL_FILE.read_text(encoding="utf-8")
    for line in text.splitlines():
        line = line.strip()
        if line and not line.startswith("#"):
            return line
    raise SystemExit(f"No URL found in {URL_FILE}")


def render_styled_qr(url: str, box_size: int) -> Image.Image:
    qr = qrcode.QRCode(
        version=None,
        error_correction=ERROR_CORRECT_H,
        box_size=box_size,
        border=2,
    )
    qr.add_data(url)
    qr.make(fit=True)
    img = qr.make_image(
        image_factory=StyledPilImage,
        module_drawer=RoundedModuleDrawer(),
        color_mask=RadialGradiantColorMask(
            back_color=BG,
            center_color=DEEP,
            edge_color=FG_LIGHT,
        ),
    )
    return img.convert("RGBA")


def _rounded_mask(size: int, radius: int) -> Image.Image:
    mask = Image.new("L", (size, size), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, size - 1, size - 1), radius=radius, fill=255)
    return mask


def create_logo_badge(diameter: int) -> Image.Image:
    """White rounded tile with square logo centered."""
    if not LOGO.exists():
        raise SystemExit(f"Logo not found: {LOGO}")

    pad = int(diameter * 0.1)
    inner = diameter - pad * 2
    badge = Image.new("RGBA", (diameter, diameter), (0, 0, 0, 0))
    radius = int(diameter * 0.18)

    bg = Image.new("RGBA", (diameter, diameter), WHITE + (255,))
    badge = Image.composite(bg, badge, _rounded_mask(diameter, radius))

    logo = Image.open(LOGO).convert("RGBA")
    logo.thumbnail((inner, inner), Image.Resampling.LANCZOS)
    lx = (diameter - logo.width) // 2
    ly = (diameter - logo.height) // 2
    badge.paste(logo, (lx, ly), logo if logo.mode == "RGBA" else None)

    draw = ImageDraw.Draw(badge)
    draw.rounded_rectangle(
        (1, 1, diameter - 2, diameter - 2),
        radius=radius,
        outline=ACCENT + (180,),
        width=max(2, diameter // 80),
    )
    return badge


def embed_logo(img: Image.Image) -> Image.Image:
    base = img.convert("RGBA")
    size = int(base.width * 0.26)
    badge = create_logo_badge(size)
    x = (base.width - badge.width) // 2
    y = (base.height - badge.height) // 2
    base.alpha_composite(badge, (x, y))
    return base


def add_modern_frame(img: Image.Image, padding: int = 48, radius: int = 56) -> Image.Image:
    w, h = img.size
    total_w, total_h = w + padding * 2, h + padding * 2
    frame = Image.new("RGBA", (total_w, total_h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(frame)

    for i, alpha in enumerate((40, 70, 110)):
        inset = 3 - i
        draw.rounded_rectangle(
            (inset, inset, total_w - 1 - inset, total_h - 1 - inset),
            radius=radius + 4,
            fill=ACCENT + (alpha,),
        )

    draw.rounded_rectangle(
        (padding - 6, padding - 6, w + padding + 5, h + padding + 5),
        radius=radius - 4,
        fill=WHITE + (255,),
    )
    draw.rounded_rectangle(
        (padding - 6, padding - 6, w + padding + 5, h + padding + 5),
        radius=radius - 4,
        outline=FG_LIGHT + (120,),
        width=2,
    )

    frame.paste(img, (padding, padding), img)
    return frame.filter(ImageFilter.UnsharpMask(radius=1, percent=80, threshold=2))


def save_outputs(url: str) -> None:
    QR_DIR.mkdir(exist_ok=True)

    screen = render_styled_qr(url, box_size=14)
    screen = embed_logo(screen)
    screen = add_modern_frame(screen, padding=40, radius=48)
    screen_path = QR_DIR / "menu-qr.png"
    screen.save(screen_path, "PNG", optimize=True)

    large = render_styled_qr(url, box_size=28)
    large = embed_logo(large)
    large = add_modern_frame(large, padding=80, radius=96)
    print_path = QR_DIR / "menu-qr-print.png"
    large.save(print_path, "PNG", dpi=(300, 300))

    sticker = render_styled_qr(url, box_size=18)
    sticker = embed_logo(sticker)
    sticker = add_modern_frame(sticker, padding=44, radius=52)
    sticker_path = QR_DIR / "menu-qr-square.png"
    sticker.save(sticker_path, "PNG", optimize=True)

    badge_path = QR_DIR / "negresco-badge.png"
    create_logo_badge(400).save(badge_path, "PNG")

    print(f"Menu URL : {url}")
    print(f"Saved    : {screen_path.relative_to(ROOT)}")
    print(f"Saved    : {print_path.relative_to(ROOT)}")
    print(f"Saved    : {sticker_path.relative_to(ROOT)}")
    print(f"Saved    : {badge_path.relative_to(ROOT)}")


if __name__ == "__main__":
    save_outputs(read_menu_url())
