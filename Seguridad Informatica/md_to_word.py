# -*- coding: utf-8 -*-
"""Convierte el Markdown a HTML para abrir en Word y guardar como .docx (sin dependencias)."""
import re
import html
from pathlib import Path

def esc(s):
    return html.escape(s, quote=True)

def bold_replace(text):
    return re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)

def parse_table_line(line):
    line = line.strip()
    if not line.startswith("|") or not line.endswith("|"):
        return None
    return [c.strip() for c in line[1:-1].split("|")]

def is_sep_row(cells):
    return cells and all(re.match(r"^\-+$", c) for c in cells)

def md_to_html(md_path, html_path):
    content = Path(md_path).read_text(encoding="utf-8")
    lines = content.splitlines()

    out = []
    out.append('<!DOCTYPE html><html lang="es"><head><meta charset="UTF-8"/>')
    out.append('<meta name="ProgId" content="Word.Document"/>')
    out.append('<title>Análisis de Seguridad de la Información</title>')
    out.append('<style>body{font-family:Calibri,sans-serif;font-size:11pt;margin:2cm;}')
    out.append('table{border-collapse:collapse;width:100%;margin:1em 0;}')
    out.append('th,td{border:1px solid #333;padding:6px;text-align:left;}')
    out.append('th{background:#f0f0f0;font-weight:bold;}')
    out.append('h1{font-size:18pt;} h2{font-size:14pt;} h3{font-size:12pt;}</style></head><body>')

    i = 0
    while i < len(lines):
        line = lines[i]
        s = line.strip()

        if s.startswith("# ") and not s.startswith("## "):
            out.append("<h1>" + esc(s[2:].strip()) + "</h1>")
            i += 1
            continue
        if s.startswith("## ") and not s.startswith("### "):
            out.append("<h2>" + esc(s[3:].strip()) + "</h2>")
            i += 1
            continue
        if s.startswith("### "):
            out.append("<h3>" + esc(s[4:].strip()) + "</h3>")
            i += 1
            continue
        if s == "---":
            i += 1
            continue

        if s.startswith("|") and s.endswith("|"):
            rows = []
            j = i
            while j < len(lines) and lines[j].strip().startswith("|") and lines[j].strip().endswith("|"):
                cells = parse_table_line(lines[j])
                if cells and not is_sep_row(cells):
                    rows.append(cells)
                j += 1
            i = j
            if rows:
                out.append("<table>")
                for ri, row_cells in enumerate(rows):
                    tag = "th" if ri == 0 else "td"
                    out.append("<tr>")
                    for c in row_cells:
                        out.append("<" + tag + ">" + bold_replace(esc(c)) + "</" + tag + ">")
                    out.append("</tr>")
                out.append("</table>")
            continue

        if s.startswith("- "):
            out.append("<p>• " + bold_replace(esc(s[2:])) + "</p>")
        elif s:
            out.append("<p>" + bold_replace(esc(s)) + "</p>")
        i += 1

    out.append("</body></html>")
    Path(html_path).write_text("".join(out), encoding="utf-8")
    print("HTML guardado:", Path(html_path).absolute())
    print("Abre este archivo con Microsoft Word y usa Guardar como > Documento de Word (.docx)")

if __name__ == "__main__":
    base = Path(__file__).parent
    md_file = base / "PLANTILLA_ANALISIS_SEGURIDAD_INFORMACION.md"
    html_file = base / "PLANTILLA_ANALISIS_SEGURIDAD_INFORMACION.docx.html"
    if not md_file.exists():
        print("No se encontró:", md_file)
        exit(1)
    md_to_html(md_file, html_file)
