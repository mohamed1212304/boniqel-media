"""Build six 1920x1080 OMR Reviews gallery images from the public help screenshots.

Shapes and image clipping are drawn antialiased with cairo; text is set with
Pillow in Inter (the BONIQEL brand font). Colours are the brand tokens from
docs/DESIGN_SYSTEM.md. All screenshots come from boniqel/public/help (already
public on the help page, example data only).
"""

import io
import sys
from pathlib import Path

import cairocffi as cairo
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HELP = Path("/home/claude/boniqel/public/help")
LOGO = Path("/home/claude/boniqel/public/brand/boniqel-primary.webp")
FONTS = Path("/usr/share/fonts/opentype/inter")
OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "/home/claude/omr-media/out")

W, H = 1920, 1080
SPLIT = 900  # left text panel | right brand panel
PAPER = (0xF2 / 255, 0xF2 / 255, 0xF5 / 255)
VIOLET = (0x35 / 255, 0x32 / 255, 0xC9 / 255)
NIGHT = (0x0D / 255, 0x0B / 255, 0x30 / 255)
ORANGE = (0xFF / 255, 0x91 / 255, 0x4C / 255)
INK = (0x0D, 0x0B, 0x30)
INK2 = (0x5A, 0x5A, 0x6E)
PRIMARY = (0x35, 0x32, 0xC9)

PHONE_H = 820
SHOT_W, SHOT_H = 624, 1216
PHONE_W = round(SHOT_W * PHONE_H / SHOT_H)
BEZEL = 10
RADIUS = 44

SLIDES = [
    {
        "file": "omr-01-digitale-stempelkarte.png",
        "head": "Digitale Stempelkarte, ohne App",
        "sub": "Für Cafés, Friseure und kleine Läden. Die Karte liegt im Apple Wallet, Google Wallet oder im Browser.",
        "foot": "9,99 € im Monat · 14 Tage kostenlos testen",
        "shots": ["start-preview-de", "reward-card-de"],
    },
    {
        "file": "omr-02-karte-holen.png",
        "head": "Karte sofort im Handy",
        "sub": "QR-Code scannen, Vornamen eingeben, fertig. Ohne Konto und ohne Passwort. Auf Wunsch kommt die Karte ins Wallet.",
        "shots": ["join-page-de", "card-wallet-de"],
    },
    {
        "file": "omr-03-stempeln.png",
        "head": "Stempeln an der Theke",
        "sub": "Dein Team scannt den Code des Kunden, jeder Code gilt nur zwei Minuten. Ist die Karte voll, löst dein Team die Prämie an der Kasse ein.",
        "shots": ["counter-result-de", "reward-counter-de"],
    },
    {
        "file": "omr-04-karte-gestalten.png",
        "head": "Deine Karte, dein Look",
        "sub": "Logo, Farbe, Stempelsymbol und Prämie wählst du selbst. Mit Vorschau für Apple Wallet und Google Wallet.",
        "shots": ["design-preview-de", "design-colours-de"],
    },
    {
        "file": "omr-05-kunden-auswertung.png",
        "head": "Kunden und Auswertung",
        "sub": "Kundenliste mit dem Verlauf jeder Karte und Auswertung je Programm: Buchungen, aktive und neue Kunden, eingelöste Prämien.",
        "shots": ["customers-list-de", "customers-insights-de"],
    },
    {
        "file": "omr-06-gutscheine-plakat.png",
        "head": "Gutscheine und QR-Plakat",
        "sub": "Gutscheine anlegen und einlösen, einmal je Kunde. Den QR-Code druckst du als Plakat oder sicherst ihn als PDF.",
        "shots": ["vouchers-list-de", "qr-poster-de"],
    },
]


def screenshot(name: str) -> Image.Image:
    im = Image.open(HELP / f"{name}.webp").convert("RGB")
    if name == "customers-insights-de":
        # Hide the referral promo box (not part of this listing); the band
        # between the "Letzte acht Wochen" row and the bottom bar becomes page
        # background, exactly the colour around it.
        bg = im.getpixel((10, 860))
        ImageDraw.Draw(im).rectangle((0, 850, SHOT_W, 1108), fill=bg)
    return im.resize((PHONE_W, PHONE_H), Image.LANCZOS)


def surface_from_pil(im: Image.Image) -> cairo.ImageSurface:
    buf = io.BytesIO()
    im.save(buf, format="PNG")
    buf.seek(0)
    return cairo.ImageSurface.create_from_png(buf)


def rounded(ctx, x, y, w, h, r):
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -1.5708, 0)
    ctx.arc(x + w - r, y + h - r, r, 0, 1.5708)
    ctx.arc(x + r, y + h - r, r, 1.5708, 3.1416)
    ctx.arc(x + r, y + r, r, 3.1416, 4.7124)
    ctx.close_path()


def shadow_layer(boxes) -> Image.Image:
    """Soft drop shadows, drawn and blurred at quarter size."""
    q = 4
    small = cairo.ImageSurface(cairo.FORMAT_ARGB32, W // q, H // q)
    c = cairo.Context(small)
    for x, y, w, h in boxes:
        rounded(c, (x + 0) / q, (y + 28) / q, w / q, h / q, RADIUS / q)
        c.set_source_rgba(0, 0, 0, 0.45)
        c.fill()
    buf = io.BytesIO()
    small.write_to_png(buf)
    buf.seek(0)
    im = Image.open(buf).convert("RGBA").filter(ImageFilter.GaussianBlur(9))
    return im.resize((W, H), Image.BILINEAR)


def wrap(draw, text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=font) <= width:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    lines.append(cur)
    return lines


def build(slide) -> Image.Image:
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)

    # Left panel
    ctx.set_source_rgb(*PAPER)
    ctx.rectangle(0, 0, SPLIT, H)
    ctx.fill()

    # Right brand panel: violet to night
    grad = cairo.LinearGradient(SPLIT, 0, W, H)
    grad.add_color_stop_rgb(0, *VIOLET)
    grad.add_color_stop_rgb(1, *NIGHT)
    ctx.set_source(grad)
    ctx.rectangle(SPLIT, 0, W - SPLIT, H)
    ctx.fill()

    # Phone positions (staggered)
    fw, fh = PHONE_W + 2 * BEZEL, PHONE_H + 2 * BEZEL
    gap = 56
    x1 = SPLIT + (W - SPLIT - (2 * fw + gap)) // 2
    x2 = x1 + fw + gap
    y1, y2 = (H - fh) // 2 - 34, (H - fh) // 2 + 34
    frames = [(x1, y1), (x2, y2)]

    base = Image.frombuffer("RGBA", (W, H), bytes(surf.get_data()), "raw", "BGRA", 0, 1).copy()
    base = Image.alpha_composite(base, shadow_layer([(x, y, fw, fh) for x, y in frames]))

    surf2 = surface_from_pil(base)
    ctx2 = cairo.Context(surf2)
    for (x, y), name in zip(frames, slide["shots"]):
        rounded(ctx2, x, y, fw, fh, RADIUS)
        ctx2.set_source_rgb(1, 1, 1)
        ctx2.fill()
        shot = surface_from_pil(screenshot(name))
        ctx2.save()
        rounded(ctx2, x + BEZEL, y + BEZEL, PHONE_W, PHONE_H, RADIUS - BEZEL)
        ctx2.clip()
        ctx2.set_source_surface(shot, x + BEZEL, y + BEZEL)
        ctx2.paint()
        ctx2.restore()
        # hairline around the bezel
        rounded(ctx2, x + 0.5, y + 0.5, fw - 1, fh - 1, RADIUS)
        ctx2.set_source_rgba(0x0D / 255, 0x0B / 255, 0x30 / 255, 0.18)
        ctx2.set_line_width(1)
        ctx2.stroke()

    buf = io.BytesIO()
    surf2.write_to_png(buf)
    buf.seek(0)
    img = Image.open(buf).convert("RGB")
    d = ImageDraw.Draw(img)

    # Logo
    logo = Image.open(LOGO).convert("RGBA")
    lh = 58
    logo = logo.resize((round(logo.width * lh / logo.height), lh), Image.LANCZOS)
    img.paste(logo, (110, 100), logo)

    # Headline and subline
    f_head = ImageFont.truetype(str(FONTS / "Inter-Bold.otf"), 74)
    f_sub = ImageFont.truetype(str(FONTS / "Inter-Regular.otf"), 36)
    f_foot = ImageFont.truetype(str(FONTS / "Inter-SemiBold.otf"), 32)
    f_url = ImageFont.truetype(str(FONTS / "Inter-Medium.otf"), 30)
    maxw = SPLIT - 110 - 90

    head_lines = wrap(d, slide["head"], f_head, maxw)
    sub_lines = wrap(d, slide["sub"], f_sub, maxw)
    head_lh, sub_lh = 86, 52
    block = len(head_lines) * head_lh + 40 + len(sub_lines) * sub_lh
    y = max(250, (H - block) // 2 - 10)
    for line in head_lines:
        d.text((110, y), line, font=f_head, fill=INK)
        y += head_lh
    y += 40
    for line in sub_lines:
        d.text((110, y), line, font=f_sub, fill=INK2)
        y += sub_lh

    if slide.get("foot"):
        d.text((110, H - 196), slide["foot"], font=f_foot, fill=INK)
    d.text((110, H - 140), "boniqel.com", font=f_url, fill=PRIMARY)
    return img


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for s in SLIDES:
        img = build(s)
        path = OUT / s["file"]
        img.save(path, format="PNG")
        print(path, img.size, path.stat().st_size // 1024, "KB")


if __name__ == "__main__":
    main()
