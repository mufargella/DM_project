"""Render the team study guides (English + Egyptian Arabic) from HTML to PDF.

Sources live in scripts/study_guide/ (en.html, ar.html, style.css) and use the figures in
reports/figures/. A headless Chromium browser (Edge or Chrome) prints them, because it shapes
Arabic right-to-left text correctly. Outputs: docs/Study_Guide_EN.pdf, docs/Study_Guide_AR.pdf.
"""
from __future__ import annotations

import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "scripts" / "study_guide"
OUT = ROOT / "docs"

CANDIDATES = [
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    "msedge", "google-chrome", "chromium", "chromium-browser", "chrome",
]


def find_browser() -> str:
    for c in CANDIDATES:
        if Path(c).exists():
            return c
        found = shutil.which(c)
        if found:
            return found
    sys.exit("No Edge/Chrome/Chromium found to print the PDFs.")


def render(browser: str, html: Path, pdf: Path) -> None:
    subprocess.run([browser, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                    "--allow-file-access-from-files", f"--print-to-pdf={pdf}", html.as_uri()],
                   check=True, capture_output=True, timeout=180)
    print("wrote", pdf)


if __name__ == "__main__":
    browser = find_browser()
    langs = sys.argv[1:] or ["en", "ar"]
    for lang in langs:
        render(browser, SRC / f"{lang}.html", OUT / f"Study_Guide_{lang.upper()}.pdf")
