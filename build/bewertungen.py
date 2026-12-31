#!/usr/bin/env python3
"""Baut die Google-Bewertungen in die Website ein.

Zahlen und Texte stehen in build/bewertungen.json. Nach jeder Änderung dort:
    python3 build/bewertungen.py
Das Skript ersetzt nur die Bereiche zwischen den BEWERTUNGEN-Markierungen.

Regeln (Heilmittelwerbegesetz, § 5b UWG):
- Texte wörtlich übernehmen, auch Tippfehler.
- Keine Bewertung mit Wirkung, Heilung, "Dr.", "Arzt" oder "der Beste".
- Der Hinweis zur Echtheit bleibt direkt an den Sternen.
"""
import html, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(ROOT, 'build', 'bewertungen.json'), encoding='utf-8'))
PLATZ = '0x0:' + hex(int(D['profil'].split('cid=')[1]))
e = lambda s: html.escape(s, quote=True)


def link(stimme):
    """Direktlink zur einzelnen Bewertung auf Google."""
    return f'https://www.google.com/maps/reviews/data=!4m6!14m5!1m4!2m3!1s{stimme["id"]}!2m1!1s{PLATZ}'


def sterne(n, wert=None):
    return f'<span class="stars" role="img" aria-label="{wert or n} von 5 Sternen">' + '<svg aria-hidden="true"><use href="#i-star"/></svg>' * n + '</span>'


def badge(pre):
    """Sterne-Zeile im Kopf und unter den Bewertungen."""
    return (f'<div class="rating"><a href="{e(D["profil"])}" rel="noopener"><img src="{pre}img/google-g.png" alt="Google" width="20" height="20">'
            f'<b>{D["sterne"]}</b>{sterne(5, D["sterne"])}<span>{D["anzahl"]} Google-Bewertungen</span></a>'
            f'<a class="echt" href="{pre}impressum/index.html#bewertungen">Echtheit wird nicht geprüft</a></div>')


def karten(stimmen, pre):
    return '<ul class="stimmen">' + ''.join(
        f'<li>{sterne(s["sterne"])}<blockquote><p>{e(s["text"])}</p></blockquote>'
        f'<div class="wer"><b>{e(s["name"])}</b><a href="{e(link(s))}" rel="noopener">'
        f'<img src="{pre}img/google-g.png" alt="" width="16" height="16" loading="lazy">Auf Google lesen</a></div></li>'
        for s in stimmen) + '</ul>'


def liste(pre):
    """Die ersten Bewertungen sofort, der Rest samt Google-Link zum Ausklappen."""
    n = D['sofort_sichtbar']
    return (f'{karten(D["stimmen"][:n], pre)}{badge(pre)}'
            f'<details class="mehr"><summary><span class="auf">Mehr Bewertungen</span><span class="zu">Weniger anzeigen</span></summary>'
            f'{karten(D["stimmen"][n:], pre)}'
            f'<p class="alle"><a class="btn ghost" href="{e(D["profil"])}" rel="noopener">Alle {D["anzahl"]} Bewertungen auf Google</a></p></details>')


def main():
    for seite in ('index.html', 'praxis/index.html'):
        pfad = os.path.join(ROOT, seite)
        pre = '../' * seite.count('/')
        s = open(pfad, encoding='utf-8').read()
        for name, neu in (('BADGE', badge(pre)), ('LISTE', liste(pre))):
            muster = re.compile(rf'<!-- BEWERTUNGEN {name} -->.*?<!-- /BEWERTUNGEN {name} -->', re.S)
            s = muster.sub(lambda m: f'<!-- BEWERTUNGEN {name} -->{neu}<!-- /BEWERTUNGEN {name} -->', s)
        open(pfad, 'w', encoding='utf-8').write(s)
        print('aktualisiert:', seite)


if __name__ == '__main__':
    main()
