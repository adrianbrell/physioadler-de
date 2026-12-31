#!/usr/bin/env python3
"""Baut die Team-Galerie auf der Startseite aus build/team.json.

Person ändern oder ergänzen: build/team.json bearbeiten, Foto als img/team-vorname.webp ablegen
und bei "foto" eintragen (z. B. "team-eduard.webp"). Ein "?" erscheint gelb als "folgt". Dann:
    python3 build/team.py
Bewusst minimal: Name, Rolle, ein Schwerpunkt. Ausbildung und Fortbildungen gehören auf die Seite Über uns (/praxis/).
Nur echte Fotos mit schriftlicher Einwilligung. Qualifikationen nur, wenn sie belegt sind.
"""
import html, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T = json.load(open(os.path.join(ROOT, 'build', 'team.json'), encoding='utf-8'))
e = lambda s: html.escape(s, quote=True)
offen = lambda s, was='folgt': f'<mark class="offen">{was}</mark>' if s == '?' else e(s)
FIGUR = '<svg viewBox="0 0 80 100" aria-hidden="true"><circle cx="40" cy="38" r="15"/><path d="M8 100C8 74 21 61 40 61s32 13 32 39z"/></svg>'


def name(i, p):
    return f'Teammitglied {i + 1}' if p['name'] == '?' else p['name']


def foto(i, p, gross):
    if not p['foto']:
        return FIGUR + (f'<span>Foto folgt</span>' if gross else '')
    alt = f'{name(i, p)}, {p["rolle"]} bei Physiotherapie Physioadler' if gross else ''
    return f'<img src="img/{e(p["foto"])}" alt="{e(alt)}" loading="lazy">'


gross = ''.join(f'<div class="g-foto{"" if i else " an"}">{foto(i, p, True)}</div>' for i, p in enumerate(T))
klein = ''.join(f'<button type="button" role="tab" id="g-k{i}" aria-controls="g-t{i}" aria-selected="{"false" if i else "true"}" aria-label="{e(name(i, p))}">{foto(i, p, False)}</button>' for i, p in enumerate(T))
texte = ''.join(
    f'<div class="g-text{"" if i else " an"}" id="g-t{i}"><h3>{offen(p["name"], "Name folgt")}</h3>'
    f'<p>{e(p["rolle"])}<br>{"<b>Schwerpunkt:</b> " + offen(p["kann"])}</p></div>' for i, p in enumerate(T))
assert all(len(p['kann']) <= 40 for p in T), 'Schwerpunkt bitte kurz halten, höchstens 40 Zeichen'
neu = f'<div class="galerie" data-galerie><div class="g-gross">{gross}</div><div class="g-klein" role="tablist" aria-label="Team">{klein}</div>{texte}</div>'

pfad = os.path.join(ROOT, 'index.html')
s = open(pfad, encoding='utf-8').read()
s, n = re.subn(r'<!-- TEAM -->.*?<!-- /TEAM -->', lambda m: f'<!-- TEAM -->{neu}<!-- /TEAM -->', s, flags=re.S)
assert n == 1
open(pfad, 'w', encoding='utf-8').write(s)
print(len(T), 'Personen eingebaut')
