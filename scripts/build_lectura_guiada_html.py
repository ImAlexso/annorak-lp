#!/usr/bin/env python3
from pathlib import Path
import html
import re

SRC = Path("docs/06_lectura_guiada.md")
OUT = Path("study/lectura-guiada.html")

if not SRC.exists():
    raise SystemExit("No existe docs/06_lectura_guiada.md. Crea primero ese archivo.")

OUT.parent.mkdir(parents=True, exist_ok=True)

text = SRC.read_text(encoding="utf-8")


def inline_md(value: str) -> str:
    value = html.escape(value)
    value = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", value)
    value = re.sub(r"`(.+?)`", r"<code>\1</code>", value)
    return value


def slugify(value: str) -> str:
    value = value.lower().strip()
    value = re.sub(r"[^a-z0-9áéíóúñü]+", "-", value)
    value = value.strip("-")
    return value or "section"


def md_to_html(md: str) -> tuple[str, list[tuple[str, str]]]:
    out = []
    toc = []
    in_ul = False
    opened_chapter = False

    def close_ul():
        nonlocal in_ul
        if in_ul:
            out.append("</ul>")
            in_ul = False

    for line in md.splitlines():
        s = line.strip()

        if not s:
            close_ul()
            continue

        if s == "---":
            close_ul()
            out.append("<hr>")
            continue

        if s.startswith("# "):
            close_ul()
            out.append(f"<h1>{inline_md(s[2:])}</h1>")
            continue

        if s.startswith("## "):
            close_ul()
            if opened_chapter:
                out.append("</section>")
            title = s[3:].strip()
            section_id = slugify(title)
            toc.append((section_id, title))
            out.append(f"<section class='chapter' id='{section_id}'>")
            out.append(f"<h2>{inline_md(title)}</h2>")
            opened_chapter = True
            continue

        if s.startswith("- "):
            if not in_ul:
                out.append("<ul>")
                in_ul = True
            out.append(f"<li>{inline_md(s[2:])}</li>")
            continue

        close_ul()

        if s.startswith(">"):
            out.append(f"<blockquote>{inline_md(s[1:].strip())}</blockquote>")
        else:
            out.append(f"<p>{inline_md(s)}</p>")

    close_ul()

    if opened_chapter:
        out.append("</section>")

    return "\n".join(out), toc


body, toc = md_to_html(text)

toc_html = "\n".join(
    f'<a href="#{section_id}">{html.escape(title)}</a>'
    for section_id, title in toc
)

page = """<!doctype html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <title>Lectura guiada — Annorak</title>
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <link rel="stylesheet" href="lectura-guiada.css">
</head>
<body>
  <header>
    <div class="inner">
      <h1>Lectura guiada Annorak</h1>
      <p>Guion largo para leer de principio a fin y entender la propuesta sin saltar entre tarjetas.</p>
      <div class="toolbar">
        <button onclick="window.print()" class="primary">Imprimir / Guardar PDF</button>
        <button onclick="document.body.style.fontSize='110%'">Texto +</button>
        <button onclick="document.body.style.fontSize='100%'">Reset</button>
      </div>
    </div>
  </header>

  <div class="layout">
    <aside>
      <h3>Índice</h3>
      <a href="#top">Inicio</a>
      __TOC__
      <p style="font-size:13px;color:#64748b;">Consejo: lee una vez seguido. Luego usa las cards para repaso.</p>
    </aside>

    <main id="top">
      __BODY__
    </main>
  </div>
</body>
</html>
"""

page = page.replace("__TOC__", toc_html)
page = page.replace("__BODY__", body)

OUT.write_text(page, encoding="utf-8")
print(f"Generado: {OUT}")
