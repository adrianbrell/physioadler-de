#!/usr/bin/env python3
"""Baut das Menü auf allen Seiten, Desktop und Handy.

Neue Seite oder Leistung? Hier in THERAPIEN oder SEITEN eintragen, dann:
    python3 build/menue.py
"""
import glob, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
THERAPIEN = [('krankengymnastik', 'Krankengymnastik'), ('manuelle-therapie', 'Manuelle Therapie'), ('kiefergelenk-cmd', 'Kiefergelenk (CMD)'),
             ('lymphdrainage', 'Lymphdrainage'), ('massage', 'Massage')]
SEITEN = [('praxis/index.html', 'Praxis und Team'), ('index.html#faq', 'Häufige Fragen'), ('kontakt/index.html', 'Kontakt')]
TEL = '<a class="{k}" href="tel:+4973125083612"><svg class="ic" aria-hidden="true"><use href="#i-phone"/></svg><span>{t}</span></a>'


def menue(seite, p):
    a = lambda ziel, text, k='': f'<a{k} href="{p}{ziel}"' + (' aria-current="page"' if ziel == seite else '') + f'>{text}</a>'
    leistungen = ''.join('<li>' + a(f'therapien/{s}/index.html', f'<img src="{p}img/icon-{s}.svg" alt="" width="44" height="44" loading="lazy">{n}') + '</li>' for s, n in THERAPIEN)
    alle = a('therapien/index.html', 'Alle Therapien im Überblick', ' class="alle-t"')
    aktiv = ' class="hat-unter aktiv"' if seite.startswith('therapien/') else ' class="hat-unter"'
    return (f'<nav class="nav" aria-label="Hauptmenü"><div class="in"><a class="logo" href="{p}index.html"><img src="{p}img/logo.webp" alt="Physiotherapie Physioadler, zur Startseite" width="170" height="44"></a>\n'
            f'<ul class="haupt"><li{aktiv}>{a("therapien/index.html", "Therapien")}<button type="button" class="pfeil" aria-label="Therapien anzeigen" aria-expanded="false" aria-controls="unter"></button>'
            f'<div class="unter" id="unter"><ul>{leistungen}</ul>{alle}</div></li>' + ''.join(f'<li>{a(z, t)}</li>' for z, t in SEITEN) + '</ul>\n'
            f'<div class="right">{TEL.format(k="call", t="0731 250 83 612")}<button class="menu" type="button" aria-label="Menü öffnen" aria-expanded="false" aria-controls="drawer"><i></i><i></i><i></i></button></div></div>\n'
            f'<div class="drawer" id="drawer"><p class="gruppe">Therapien</p><ul class="d-t">{leistungen}</ul>{alle}'
            f'<p class="gruppe">Praxis</p><ul class="d-s"><li>{a("index.html", "Startseite")}</li><li>{a("praxis/index.html", "Praxis und Team")}</li><li>{a("index.html#bewertungen", "Bewertungen")}</li>'
            f'<li>{a("index.html#faq", "Häufige Fragen")}</li><li>{a("kontakt/index.html", "Kontakt und Anfahrt")}</li><li>{a("kontakt/index.html#rueckruf", "Rückruf anfordern")}</li></ul>'
            f'{TEL.format(k="btn", t="0731 250 83 612")}<p class="d-r">{a("impressum/index.html", "Impressum")}{a("datenschutz/index.html", "Datenschutz")}</p></div></nav>')


for pfad in sorted(glob.glob(os.path.join(ROOT, '**', '*.html'), recursive=True)):
    seite = os.path.relpath(pfad, ROOT).replace(os.sep, '/')
    p = '/' if seite == '404.html' else '../' * seite.count('/')
    s = open(pfad, encoding='utf-8').read()
    neu, n = re.subn(r'<nav class="nav".*?</nav>', lambda m: menue(seite, p), s, count=1, flags=re.S)
    assert n == 1, seite
    open(pfad, 'w', encoding='utf-8').write(neu)
print('Menü auf allen Seiten gebaut')
