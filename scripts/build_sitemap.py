"""Write pages/sitemap.xml and pages/robots.txt for emmaleonhart.com.

Lists every pages/**/index.html (plus resume.html), skipping pages marked
noindex and internal folders that start with "_". Run after adding or
removing a page:  py scripts/build_sitemap.py
"""
from pathlib import Path
import re
import subprocess

SITE = "https://emmaleonhart.com"
ROOT = Path(__file__).resolve().parent.parent
PAGES = ROOT / "pages"
# Emma's official photo (Emma, 2026-12-17: "this is my official image"), listed
# in the image sitemap so Google ties it to her pages.
PORTRAIT = f"{SITE}/emma-leonhart.jpg"
PORTRAIT_PAGES = {f"{SITE}/": (PORTRAIT,), f"{SITE}/about/": (PORTRAIT,)}
NOINDEX = re.compile(r'<meta\s+name="robots"\s+content="[^"]*noindex', re.I)


def last_modified(path: Path) -> str:
    out = subprocess.run(
        ["git", "log", "-1", "--format=%cs", "--", str(path)],
        cwd=ROOT, capture_output=True, text=True,
    ).stdout.strip()
    return out


def main() -> None:
    entries = []
    for page in sorted(PAGES.rglob("index.html")):
        rel = page.relative_to(PAGES)
        if any(part.startswith("_") for part in rel.parts):
            continue
        if NOINDEX.search(page.read_text(encoding="utf-8", errors="ignore")):
            continue
        folder = rel.parent.as_posix()
        url = f"{SITE}/" if folder == "." else f"{SITE}/{folder}/"
        entries.append((url, last_modified(page)))
    # resume.html is built by CI from resume.md
    entries.append((f"{SITE}/resume.html", last_modified(ROOT / "resume.md")))

    lines = ['<?xml version="1.0" encoding="UTF-8"?>',
             '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"'
             ' xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">']
    for url, mod in entries:
        lines.append("  <url>")
        lines.append(f"    <loc>{url}</loc>")
        if mod:
            lines.append(f"    <lastmod>{mod}</lastmod>")
        for img in PORTRAIT_PAGES.get(url, ()):
            lines.append(f"    <image:image><image:loc>{img}</image:loc></image:image>")
        lines.append("  </url>")
    lines.append("</urlset>")
    (PAGES / "sitemap.xml").write_text("\n".join(lines) + "\n", encoding="utf-8")

    (PAGES / "robots.txt").write_text(
        "User-agent: *\nAllow: /\n\nSitemap: " + SITE + "/sitemap.xml\n",
        encoding="utf-8",
    )
    print(f"{len(entries)} URLs written to pages/sitemap.xml; pages/robots.txt written")


if __name__ == "__main__":
    main()
