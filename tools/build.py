#!/usr/bin/env python3
"""Copia as partes compartilhadas (head, cabeçalho e rodapé) para todas as páginas.

Cada idioma tem as suas partes em partials/<parte>.<idioma>.html (parte = head,
header ou footer). Em cada página, o conteúdo entre <!-- <parte>:start --> e
<!-- <parte>:end --> é substituído pela parte do idioma da página, com os
marcadores {{...}} preenchidos (caminhos relativos, URLs absolutas e o idioma atual).

Rode depois de editar uma parte, criar uma página ou mudar VERSION:
    python3 tools/build.py
O 404.html é autocontido e não passa por aqui.
"""
import os
import pathlib
import re

BASE = "https://regardgames.com/"  # domínio do site (canonical, hreflang, Open Graph)
VERSION = "2"  # aumente ao mudar style.css ou script.js (cache-busting ?v=)

# Mapa de páginas: chave -> caminho de cada idioma, a partir da raiz do site.
PAGES = {
    "home": {"pt": "", "en": "en/", "es": "es/"},
    "contato": {"pt": "contato/", "en": "en/contact/", "es": "es/contacto/"},
    "privacidade": {"pt": "privacidade/", "en": "en/privacy/", "es": "es/privacidad/"},
    "aviso": {"pt": "aviso-legal/", "en": "en/legal-notice/", "es": "es/aviso-legal/"},
}
LANGS = ("pt", "en", "es")
PARTS = ("head", "header", "footer")

root = pathlib.Path(__file__).resolve().parent.parent
partials = {
    (part, lang): (root / "partials" / f"{part}.{lang}.html").read_text(encoding="utf-8").rstrip("\n")
    for part in PARTS for lang in LANGS
}
by_path = {path: (key, lang) for key, paths in PAGES.items() for lang, path in paths.items()}


def rel(start, target):
    """Link relativo da pasta `start` para a pasta `target` (ambas a partir da raiz)."""
    r = os.path.relpath(target or ".", start or ".")
    return "./" if r == "." else r + "/"


def values(path, key, lang):
    v = {
        "root": "" if not path else "../" * path.count("/"),
        "url": BASE + path,
        "v": VERSION,
        "cur_contato": ' aria-current="page"' if key == "contato" else "",
    }
    for k, paths in PAGES.items():
        v[k] = rel(path, paths[lang])
    for other in LANGS:
        v[other] = rel(path, PAGES[key][other])
        v[f"url_{other}"] = BASE + PAGES[key][other]
        v[f"cur_{other}"] = ' aria-current="true"' if other == lang else ""
    anchor_base = "" if key == "home" else v["home"]
    v["produtos"] = anchor_base + "#produtos"
    v["valores"] = anchor_base + "#valores"
    return v


def fill(text, v):
    out = re.sub(r"\{\{(\w+)\}\}", lambda m: v[m.group(1)], text)
    return out


def main():
    seen = set()
    for page in sorted(root.rglob("index.html")):
        rel_dir = page.parent.relative_to(root).as_posix()
        path = "" if rel_dir == "." else rel_dir + "/"
        if path not in by_path:
            raise SystemExit(f"página fora do mapa PAGES: {path or '/'}")
        key, lang = by_path[path]
        seen.add(path)
        v = values(path, key, lang)
        text = page.read_text(encoding="utf-8")
        new = text
        for part in PARTS:
            pattern = re.compile(rf"<!-- {part}:start -->.*?<!-- {part}:end -->", re.S)
            if not pattern.search(new):
                raise SystemExit(f"{page.relative_to(root)}: faltam os marcadores de {part}")
            block = fill(partials[(part, lang)], v)
            new = pattern.sub(lambda _: f"<!-- {part}:start -->\n{block}\n<!-- {part}:end -->", new)
        if new != text:
            page.write_text(new, encoding="utf-8")
            print(f"atualizado ({lang}):", page.relative_to(root))
    missing = set(by_path) - seen
    if missing:
        raise SystemExit("páginas do mapa sem arquivo: " + ", ".join(sorted(missing)))


if __name__ == "__main__":
    main()
