# SISTERHOOD — strona salonu

Strona salonu SISTERHOOD (ul. Janowska 59, Biała Podlaska).

- `index.html` — gotowa strona (jeden plik, zdjęcia wbudowane). To ten plik się publikuje.
- `src/site.src.html` — źródło strony (teksty, style, skrypty) ze znacznikami zdjęć.
- `src/data/` — zdjęcia przygotowane do wbudowania.
- `src/cutouts/` — wycięte sylwetki zespołu.
- `originals/` — oryginalne zdjęcia.

Przebudowa po zmianach w `src/`:

```bash
python3 src/build.py
```

## Publikacja

Strona działa pod adresem https://sisterhoodbp.pl (Netlify, domena w nazwa.pl).
Przy publikacji do Netlify wysyłany jest `index.html` razem z plikami z folderu `deploy/`
(`robots.txt`, `sitemap.xml`, `_headers`, `_redirects`, `favicon.svg`).
