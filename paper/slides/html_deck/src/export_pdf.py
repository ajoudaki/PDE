"""Export the browser deck to a static PDF, one page per slide.

Usage: python export_pdf.py [deck URL] [output PDF]

Needs Playwright with Chromium (pip install playwright; playwright install chromium)
and Pillow. Serve the deck over HTTP (for example python -m http.server in
html_deck/) so the embedded explainer pages can be styled; file:// also works.
Interactive slides are captured in their initial state.
"""
import io
import sys
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
url = sys.argv[1] if len(sys.argv) > 1 else (HERE.parent / 'index.html').as_uri()
out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE.parent.parent / 'slides.pdf'

pages = []
with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={'width': 1920, 'height': 1080}, device_scale_factor=2)
    page.goto(url)
    page.evaluate('document.fonts.ready')
    page.wait_for_timeout(3000)
    page.evaluate("document.body.classList.add('presenting'); document.getElementById('bar').style.display='none'; fit()")
    count = page.evaluate("document.querySelectorAll('.slide').length")
    for k in range(count):
        page.evaluate(f'show({k}, true)')
        page.wait_for_timeout(1500)
        png = page.screenshot(clip={'x': 0, 'y': 0, 'width': 1920, 'height': 1080})
        pages.append(Image.open(io.BytesIO(png)).convert('RGB'))
    browser.close()

pages[0].save(out, save_all=True, append_images=pages[1:], resolution=144, quality=92)
print(f'{len(pages)} slides -> {out}')
