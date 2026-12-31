"""Haengt an style.css und main.js eine Pruefsumme (?v=...), damit Handys nach Aenderungen sofort die neue Datei laden.
Nach jeder Aenderung an style.css oder main.js laufen lassen: python3 build/version.py"""
import glob, hashlib, os, re
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = {n: hashlib.sha256(open(os.path.join(R, n), 'rb').read()).hexdigest()[:8] for n in ('style.css', 'main.js')}
for f in glob.glob(R + '/**/*.html', recursive=True):
    alt = open(f, encoding='utf-8').read()
    neu = re.sub(r'((?:href|src)="[^"]*?)(style\.css|main\.js)(?:\?v=\w+)?"', lambda m: f'{m[1]}{m[2]}?v={V[m[2]]}"', alt)
    if neu != alt: open(f, 'w', encoding='utf-8').write(neu)
print(V)
