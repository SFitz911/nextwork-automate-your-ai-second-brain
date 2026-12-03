"""Draw the wiki's [[wikilink]] graph (a stand-in for a note app's graph view): pages are dots, links are lines, bigger dot = more links in."""
import math, os, re, sys
from PIL import Image, ImageDraw, ImageFont
def build(wiki):
    pages = {f[:-3] for f in os.listdir(wiki) if f.endswith(".md") and f not in ("index.md", "log.md")}
    edges = set()
    for p in pages:
        for t in re.findall(r"\[\[([^\]|#]+)", open(os.path.join(wiki, p + ".md")).read()):
            t = t.strip()
            if t in pages and t != p: edges.add((p, t))
    return sorted(pages), edges
def draw(wiki, out):
    pages, edges = build(wiki); W = H = 900; im = Image.new("RGB", (W, H), "#14181d"); d = ImageDraw.Draw(im); f = ImageFont.load_default(size=18)
    pos = {p: (W / 2 + 330 * math.cos(2 * math.pi * i / max(len(pages), 1)), H / 2 + 330 * math.sin(2 * math.pi * i / max(len(pages), 1))) for i, p in enumerate(pages)}
    for a, b in edges: d.line([pos[a], pos[b]], fill="#4b5563", width=2)
    for p in pages:
        n = sum(1 for _, b in edges if b == p); r = 10 + 4 * n; x, y = pos[p]
        d.ellipse([x - r, y - r, x + r, y + r], fill="#7c9cff"); d.text((x + r + 4, y - 9), p, font=f, fill="#e5e7eb")
    im.save(out); return len(pages), len(edges)
if __name__ == "__main__": print("pages %d, links %d" % draw(sys.argv[1], sys.argv[2]))
