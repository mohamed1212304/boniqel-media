"""English versions of the six gallery images (Capterra, GetApp, Software Advice, G2).

Same layout as make_slides.py, English texts and the *-en help screenshots.
Usage: python3 -I make_slides_en.py <output folder>
"""

import sys
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))
import make_slides as base  # noqa: E402

base.SLIDES = [
    {
        "file": "en-01-digital-stamp-card.png",
        "head": "Digital stamp card, no app",
        "sub": "For cafés, hair salons and small shops. The card lives in Apple Wallet, Google Wallet or the browser.",
        "foot": "€9.99 per month · 14-day free trial",
        "shots": ["start-preview-en", "reward-card-en"],
    },
    {
        "file": "en-02-card-on-the-phone.png",
        "head": "The card, straight on the phone",
        "sub": "Scan the QR code, enter a first name, done. No account and no password. The card can go into the wallet.",
        "shots": ["join-page-en", "card-wallet-en"],
    },
    {
        "file": "en-03-stamping.png",
        "head": "Stamping at the counter",
        "sub": "Your team scans the customer's code, each code is valid for two minutes. When the card is full, your team redeems the reward at the till.",
        "shots": ["counter-result-en", "reward-counter-en"],
    },
    {
        "file": "en-04-card-design.png",
        "head": "Your card, your look",
        "sub": "You choose the logo, colour, stamp symbol and reward, with a preview for Apple Wallet and Google Wallet.",
        "shots": ["design-preview-en", "design-colours-en"],
    },
    {
        "file": "en-05-customers-insights.png",
        "head": "Customers and insights",
        "sub": "Customer list with the history of every card, and insights per programme: bookings, active and new customers, rewards redeemed.",
        "shots": ["customers-list-en", "customers-insights-en"],
    },
    {
        "file": "en-06-vouchers-poster.png",
        "head": "Vouchers and QR poster",
        "sub": "Create and redeem vouchers, once per customer. Print the QR code as a poster or save it as a PDF.",
        "shots": ["vouchers-list-en", "qr-poster-en"],
    },
]


def screenshot(name: str) -> Image.Image:
    im = Image.open(base.HELP / f"{name}.webp").convert("RGB")
    if name.startswith("customers-insights-"):
        # Hide the merchant referral box, as in the German set.
        bg = im.getpixel((10, 860))
        ImageDraw.Draw(im).rectangle((0, 850, base.SHOT_W, 1108), fill=bg)
    return im.resize((base.PHONE_W, base.PHONE_H), Image.LANCZOS)


base.screenshot = screenshot
if len(sys.argv) > 1:
    base.OUT = Path(sys.argv[1])

if __name__ == "__main__":
    base.main()
