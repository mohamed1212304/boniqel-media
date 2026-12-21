"""Silent 16:9 product video for the directory listings (Capterra, GetApp, Software Advice).

Six gallery slides (out/omr-0*.png) plus an end card, 0.5 s crossfades, silent AAC track.
Owner decision 21.12.2026: upload without voice now, swap for the Clara version after 27.12.
"""

import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
OUT = Path(sys.argv[1] if len(sys.argv) > 1 else HERE / "video")
FONTS = Path("/usr/share/fonts/opentype/inter")
LOGO = Path("/home/claude/boniqel/public/brand/boniqel-primary.webp")
W, H = 1920, 1080
INK, INK2, PRIMARY, PAPER = (0x0D, 0x0B, 0x30), (0x5A, 0x5A, 0x6E), (0x35, 0x32, 0xC9), (0xF2, 0xF2, 0xF5)

SLIDES = sorted(HERE.glob("omr-0*.png"))
SLIDE_S = 6.0  # seconds each slide is on screen (before overlap); silent, so time to read
END_S = 5.0
FADE = 0.5


def end_card(path: Path):
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    logo = Image.open(LOGO).convert("RGBA")
    lh = 120
    logo = logo.resize((round(logo.width * lh / logo.height), lh), Image.LANCZOS)
    img.paste(logo, ((W - logo.width) // 2, 300), logo)
    f1 = ImageFont.truetype(str(FONTS / "Inter-Bold.otf"), 84)
    f2 = ImageFont.truetype(str(FONTS / "Inter-Regular.otf"), 42)
    f3 = ImageFont.truetype(str(FONTS / "Inter-SemiBold.otf"), 44)

    def center(text, font, y, fill):
        w = d.textlength(text, font=font)
        d.text(((W - w) / 2, y), text, font=font, fill=fill)

    center("14 Tage kostenlos testen", f1, 520, INK)
    center("Danach 9,99 € im Monat, monatlich kündbar.", f2, 645, INK2)
    center("Keine Zahlungsdaten nötig.", f2, 705, INK2)
    center("boniqel.com", f3, 820, PRIMARY)
    img.save(path, format="PNG")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    card = OUT / "endcard.png"
    end_card(card)
    frames = SLIDES + [card]
    durs = [SLIDE_S] * len(SLIDES) + [END_S]
    inputs = []
    for f, dur in zip(frames, durs):
        inputs += ["-loop", "1", "-t", f"{dur + FADE:.2f}", "-framerate", "30", "-i", str(f)]
    # chain xfades
    parts, last, offset = [], "0:v", 0.0
    for i in range(1, len(frames)):
        offset += durs[i - 1]
        lbl = f"x{i}"
        parts.append(f"[{last}][{i}:v]xfade=transition=fade:duration={FADE}:offset={offset:.2f}[{lbl}]")
        last = lbl
    total = sum(durs) + FADE
    parts.append(f"[{last}]format=yuv420p,fps=30[v]")
    out = OUT / "produktvideo-ohne-ton.mp4"
    cmd = ["ffmpeg", "-loglevel", "error", "-y", *inputs,
           "-f", "lavfi", "-t", f"{total:.2f}", "-i", "anullsrc=channel_layout=stereo:sample_rate=48000",
           "-filter_complex", ";".join(parts),
           "-map", "[v]", "-map", f"{len(frames)}:a",
           "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-r", "30",
           "-c:a", "aac", "-b:a", "128k", "-shortest", "-movflags", "+faststart", str(out)]
    subprocess.run(cmd, check=True)
    print(out, out.stat().st_size // 1024, "KB", f"{total:.1f}s")


if __name__ == "__main__":
    main()
