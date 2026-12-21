#!/usr/bin/env python3
"""Builds the Hamirani Academy logo kit (concept Liaison). Usage: brand.py <font.ttf> <outdir>"""
import sys, os, subprocess
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
FONT, OUT = sys.argv[1], sys.argv[2]
BLUE, RED, NAVY, LBLUE, LRED, WHITE = "#0055A4", "#EF4135", "#0B1F4B", "#6AA6F5", "#FF5A4E", "#FFFFFF"
NAME = "Hamirani Academy"
SLOGAN = "Masti ki Pathshala, à la française"   # the slogan
f = instantiateVariableFont(TTFont(FONT), {"wght": 700}); gs = f.getGlyphSet(); cmap = f.getBestCmap(); upm = f["head"].unitsPerEm
GS2 = instantiateVariableFont(TTFont(FONT), {"wght": 500}).getGlyphSet()   # the slogan, in Medium
CAP = f["OS/2"].sCapHeight
def text_path(txt, size, x, baseline, track=-0.01, gs=gs):
    s = size / upm; d = []; cx = x
    for ch in txt:
        g = cmap[ord(ch)]; pen = SVGPathPen(gs, ntos=lambda v: ("%.2f" % v).rstrip("0").rstrip("."))
        gs[g].draw(TransformPen(pen, (s, 0, 0, -s, cx, baseline))); d.append(pen.getCommands())
        cx += gs[g].width * s + track * size
    return " ".join(p for p in d if p), cx - track * size - x
def mark(c1, c2, carc, x=0, y=0, size=100, bold=False):
    k = size / 100
    r, sw, cy, a = (15, 13, 33, "M18 60 Q50 96 82 60") if bold else (13, 10, 34, "M17 58 Q50 92 83 58")
    return (f'<g transform="translate({x} {y}) scale({k})"><circle cx="27" cy="{cy}" r="{r}" fill="{c1}"/><circle cx="73" cy="{cy}" r="{r}" fill="{c2}"/>'
            f'<path d="{a}" fill="none" stroke="{carc}" stroke-width="{sw}" stroke-linecap="round"/></g>')
def svg(w, h, body, bg=None, title="Hamirani Academy"):
    r = f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg else ""
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:g} {h:g}" width="{w:g}" height="{h:g}" role="img" aria-label="{title}"><title>{title}</title>{r}{body}</svg>\n'
SCH = {"": (BLUE, RED, BLUE, NAVY), "-on-dark": (LBLUE, LRED, LBLUE, WHITE), "-navy": (NAVY,)*4, "-white": (WHITE,)*4}
def horizontal(sch, pad=10):
    c1, c2, ca, ink = SCH[sch]; size = 54; base = pad + 50 + CAP / upm * size / 2
    d, tw = text_path(NAME, size, pad + 100 + 18, base)
    return pad + 100 + 18 + tw + pad + 4, 100 + 2 * pad, mark(c1, c2, ca, pad, pad) + f'<path d="{d}" fill="{ink}"/>'
TAG = {"": BLUE, "-on-dark": "#C9D6F2", "-navy": NAVY, "-white": WHITE}
def horizontal_slogan(sch, pad=10):
    c1, c2, ca, ink = SCH[sch]; size = 46; x = pad + 100 + 18; base = 61
    d, tw = text_path(NAME, size, x, base)
    _, w1 = text_path(SLOGAN, 20, 0, 0, 0.01, GS2); ts = 20 * tw / w1          # the slogan runs exactly as wide as the name
    d2, _ = text_path(SLOGAN, ts, x, base + 32, 0.01, GS2)
    return x + tw + pad + 4, 100 + 2 * pad, mark(c1, c2, ca, pad, pad) + f'<path d="{d}" fill="{ink}"/><path d="{d2}" fill="{TAG[sch]}"/>'
def stacked_slogan(sch, pad=14):
    w, h, b = stacked(sch, pad); tw = w - 2 * pad
    _, w1 = text_path(SLOGAN, 20, 0, 0, 0.01, GS2); ts = 20 * tw / w1
    d2, _ = text_path(SLOGAN, ts, pad, h - 2 + 22, 0.01, GS2)
    return w, h + 30, b + f'<path d="{d2}" fill="{TAG[sch]}"/>'
def stacked(sch, pad=14):
    c1, c2, ca, ink = SCH[sch]; size = 44; d0, tw = text_path(NAME, size, 0, 0); w = tw + 2 * pad; ms = 130
    base = pad + ms * 0.88 + 14 + CAP / upm * size
    d, _ = text_path(NAME, size, pad, base)
    return w, base + pad + 2, mark(c1, c2, ca, (w - ms) / 2, pad - ms * 0.12, ms) + f'<path d="{d}" fill="{ink}"/>'
os.makedirs(OUT + "/svg", exist_ok=True); os.makedirs(OUT + "/png", exist_ok=True); os.makedirs(OUT + "/web", exist_ok=True)
def put(p, s): open(os.path.join(OUT, p), "w").write(s)
for sch in SCH:
    w, h, b = horizontal(sch); put(f"svg/logo-horizontal{sch}.svg", svg(w, h, b))
    w, h, b = stacked(sch); put(f"svg/logo-stacked{sch}.svg", svg(w, h, b))
    w, h, b = horizontal_slogan(sch); put(f"svg/logo-horizontal-slogan{sch}.svg", svg(w, h, b, title=NAME + ": " + SLOGAN))
    w, h, b = stacked_slogan(sch); put(f"svg/logo-stacked-slogan{sch}.svg", svg(w, h, b, title=NAME + ": " + SLOGAN))
    c1, c2, ca, _ = SCH[sch]; put(f"svg/mark{sch}.svg", svg(100, 100, mark(c1, c2, ca), title="Hamirani Academy mark"))
put("web/favicon.svg", svg(100, 100, mark(BLUE, RED, BLUE, bold=True), title="Hamirani Academy"))
def tile(px, bg, sch, inner=0.66, bold=False, radius=0):
    c1, c2, ca, _ = SCH[sch]; m = px * inner; o = (px - m) / 2
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {px} {px}" width="{px}" height="{px}"><rect width="{px}" height="{px}" rx="{radius}" fill="{bg}"/>{mark(c1, c2, ca, o, o, m, bold)}</svg>\n'
tmp = OUT + "/.tmp"; os.makedirs(tmp, exist_ok=True)
def png(svgtext, dest, w=None, h=None, bg=None):
    t = os.path.join(tmp, "t.svg"); open(t, "w").write(svgtext); a = ["rsvg-convert", t, "-o", os.path.join(OUT, dest)]
    if w: a += ["-w", str(w)]
    if h: a += ["-h", str(h)]
    if bg: a += ["-b", bg]
    subprocess.run(a, check=True)
rd = lambda p: open(os.path.join(OUT, p)).read()
png(rd("svg/logo-horizontal.svg"), "png/logo-horizontal.png", w=1600)
png(rd("svg/logo-horizontal-white.svg"), "png/logo-horizontal-white.png", w=1600)
png(rd("svg/logo-horizontal-on-dark.svg"), "png/logo-horizontal-on-dark.png", w=1600)
png(rd("svg/logo-horizontal-navy.svg"), "png/logo-horizontal-navy.png", w=1600)
png(rd("svg/logo-stacked.svg"), "png/logo-stacked.png", w=1200)
png(rd("svg/logo-stacked-on-dark.svg"), "png/logo-stacked-on-dark.png", w=1200)
for sch in SCH: png(rd(f"svg/logo-horizontal-slogan{sch}.svg"), f"png/logo-horizontal-slogan{sch}.png", w=1600)
png(rd("svg/logo-stacked-slogan.svg"), "png/logo-stacked-slogan.png", w=1200)
png(rd("svg/logo-stacked-slogan-on-dark.svg"), "png/logo-stacked-slogan-on-dark.png", w=1200)
png(rd("svg/mark.svg"), "png/mark.png", w=1024)
png(tile(1024, WHITE, "", 0.62), "png/profile-picture.png")
png(tile(1024, NAVY, "-on-dark", 0.62), "png/profile-picture-on-dark.png")
png(tile(180, WHITE, "", 0.70, True), "web/apple-touch-icon.png")
png(tile(192, WHITE, "", 0.70, True), "web/icon-192.png")
png(tile(512, WHITE, "", 0.70, True), "web/icon-512.png")
for n in (16, 32, 48): png(rd("web/favicon.svg"), f".tmp/f{n}.png", w=n)
subprocess.run(["convert"] + [f"{tmp}/f{n}.png" for n in (16, 32, 48)] + [OUT + "/web/favicon.ico"], check=True)
# share picture 1200x630: white logo on navy
w, h, b = horizontal("-on-dark"); k = 820 / w
png(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 630" width="1200" height="630"><rect width="1200" height="630" fill="{NAVY}"/><g transform="translate({(1200-820)/2} {(630-h*k)/2}) scale({k})">{b}</g></svg>', "web/share.png")
w, h, b = horizontal_slogan("-on-dark"); k = 860 / w
png(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 630" width="1200" height="630"><rect width="1200" height="630" fill="{NAVY}"/><g transform="translate({(1200-860)/2} {(630-h*k)/2}) scale({k})">{b}</g></svg>', "web/share-slogan.png")
for n in (16, 32, 48): os.replace(f"{tmp}/f{n}.png", f"{OUT}/web/favicon-{n}.png") if n != 48 else os.remove(f"{tmp}/f{n}.png")
os.remove(tmp + "/t.svg"); os.rmdir(tmp)
w, h, b = horizontal(""); print("horizontal %.0f x %.0f" % (w, h)); w, h, b = stacked(""); print("stacked %.0f x %.0f" % (w, h))
