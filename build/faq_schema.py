#!/usr/bin/env python3
"""Baut das FAQ-Schema jeder Seite aus den sichtbaren Fragen.

Fragen und Antworten direkt in der HTML-Datei ändern (<details> im Block "faq"), dann:
    python3 build/faq_schema.py
So stehen im Schema immer genau die Texte, die auch auf der Seite stehen.
"""
import glob, html, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
text = lambda s: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', s))).strip()

for pfad in sorted(glob.glob(os.path.join(ROOT, '**', '*.html'), recursive=True)):
    s = open(pfad, encoding='utf-8').read()
    fragen = re.findall(r'<details><summary>(.*?)</summary>(.*?)</details>', s, flags=re.S)
    neu = re.sub(r'<script type="application/ld\+json">(?:(?!</script>).)*"@type": ?"FAQPage"(?:(?!</script>).)*</script>', '', s, flags=re.S)
    if fragen:
        daten = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": text(f), "acceptedAnswer": {"@type": "Answer", "text": text(a)}} for f, a in fragen]}
        neu = neu.replace('</head>', '<script type="application/ld+json">' + json.dumps(daten, ensure_ascii=False) + '</script></head>', 1)
    if neu != s:
        open(pfad, 'w', encoding='utf-8').write(neu)
    if fragen:
        print(os.path.relpath(pfad, ROOT), len(fragen), 'Fragen')
