"""Punkte im Schaubild: Zahl und Kreis sind eine gemeinsame Grafik (Zahl als Form, keine Schrift).
Grund: Browser auf dem iPhone haben den Text neben den Kreis gesetzt.
Aufruf nur bei Aenderung der Punkte: python3 build/punkte.py (braucht fonttools und brotli), danach version.py"""
import os, re
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = instantiateVariableFont(TTFont(R + '/fonts/source-sans-3-latin-wght-normal.woff2'), {'wght': 700})
GS, CM, EM = F.getGlyphSet(), F.getBestCmap(), F['head'].unitsPerEm
def punkt(z, x, y, r, px, klasse):
    g = GS[CM[ord(z)]]; b = BoundsPen(GS); g.draw(b); x0, y0, x1, y1 = b.bounds; s = px / EM
    p = SVGPathPen(GS, ntos=lambda v: f'{v:.2f}'.rstrip('0').rstrip('.'))
    g.draw(TransformPen(p, (s, 0, 0, -s, x - s * (x0 + x1) / 2, y + s * (y0 + y1) / 2)))
    return f'<g class="{klasse}"><circle class="bm-core" cx="{x}" cy="{y}" r="{r}"/><path class="bm-zahl" d="{p.getCommands()}"/></g>'
h = open(R + '/index.html', encoding='utf-8').read()
def neu(m):
    z, t, x, y = m[1], m[2], int(m[3]), int(m[4])
    return (f'<g class="bm-dot" data-n="{z}" style="{t}"><circle class="bm-ring" cx="{x}" cy="{y}" r="11"/>'
            + punkt(z, x, y, 11, 12, 'bm-gross') + punkt(z, x, y, 15, 17, 'bm-klein') + '</g>')
h, n = re.subn(r'<g class="bm-dot" data-n="(\d)" style="([^"]*)"><circle class="bm-ring" cx="(\d+)" cy="(\d+)" r="11"/>(?:<circle[^>]*/><text.*?</text>|<g class="bm-gross">.*?</g><g class="bm-klein">.*?</g>)</g>', neu, h)
assert n == 6, n
open(R + '/index.html', 'w', encoding='utf-8').write(h)
