# -*- coding: utf-8 -*-
"""Genera PLANTILLA_ANALISIS_SEGURIDAD_INFORMACION.docx usando solo biblioteca estándar (ZIP + OOXML)."""
import re
import zipfile
import xml.sax.saxutils as sax
from pathlib import Path

NS_W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"

def esc_xml(text):
    return sax.escape(str(text)) if text else ""

def run_text(text, bold=False):
    b = ' w:b="1"' if bold else ""
    return f'<w:r><w:rPr>{f"<w:b/>" if bold else ""}</w:rPr><w:t xml:space="preserve">{esc_xml(text)}</w:t></w:r>'

def run_bold(text):
    return run_text(text, bold=True)

def para(*runs):
    inner = "".join(run_text(r) if isinstance(r, str) else r for r in runs)
    return f"<w:p><w:r><w:rPr></w:rPr>{inner}</w:r></w:p>".replace("<w:r><w:rPr></w:rPr>", "").replace("</w:r></w:r>", "</w:r>")
def p(text):
    if not text:
        return "<w:p/>"
    parts = re.split(r"(\*\*[^*]+\*\*)", text)
    run_parts = []
    for part in parts:
        if not part:
            continue
        if part.startswith("**") and part.endswith("**"):
            run_parts.append(f'<w:r><w:rPr><w:b/></w:rPr><w:t xml:space="preserve">{esc_xml(part[2:-2])}</w:t></w:r>')
        else:
            run_parts.append(f'<w:r><w:t xml:space="preserve">{esc_xml(part)}</w:t></w:r>')
    return f"<w:p>{''.join(run_parts)}</w:p>" if run_parts else "<w:p/>"

def heading1(text):
    return f'<w:p><w:pPr><w:pStyle w:val="Heading1"/></w:pPr><w:r><w:t>{esc_xml(text)}</w:t></w:r></w:p>'
def heading2(text):
    return f'<w:p><w:pPr><w:pStyle w:val="Heading2"/></w:pPr><w:r><w:t>{esc_xml(text)}</w:t></w:r></w:p>'
def heading3(text):
    return f'<w:p><w:pPr><w:pStyle w:val="Heading3"/></w:pPr><w:r><w:t>{esc_xml(text)}</w:t></w:r></w:p>'

def table_to_ooxml(rows):
    out = ['<w:tbl><w:tblPr><w:tblW w:w="5000" w:type="pct"/><w:tblBorders><w:top w:val="single"/><w:left w:val="single"/><w:bottom w:val="single"/><w:right w:val="single"/></w:tblBorders></w:tblPr>']
    for ri, row_cells in enumerate(rows):
        out.append("<w:tr>")
        for cell_text in row_cells:
            cell_text = re.sub(r"\*\*([^*]+)\*\*", r"\1", cell_text)  # quitar **
            tag = "w:tc"  # todas como celdas normales
            out.append(f"<w:tc><w:tcPr><w:tcW w:w=\"2000\" w:type=\"dxa\"/></w:tcPr><w:p><w:r><w:t xml:space=\"preserve\">{esc_xml(cell_text)}</w:t></w:r></w:p></w:tc>")
        out.append("</w:tr>")
    out.append("</w:tbl>")
    return "".join(out)

def parse_table_line(line):
    s = line.strip()
    if not s.startswith("|") or not s.endswith("|"):
        return None
    return [c.strip() for c in s[1:-1].split("|")]
def is_sep(cells):
    return cells and all(re.match(r"^\-+$", c) for c in cells)

def md_to_docx(md_path, docx_path):
    content = Path(md_path).read_text(encoding="utf-8")
    lines = content.splitlines()

    body = []
    i = 0
    while i < len(lines):
        line = lines[i]
        s = line.strip()

        if s.startswith("# ") and not s.startswith("## "):
            body.append(heading1(s[2:].strip()))
            i += 1
            continue
        if s.startswith("## ") and not s.startswith("### "):
            body.append(heading2(s[3:].strip()))
            i += 1
            continue
        if s.startswith("### "):
            body.append(heading3(s[4:].strip()))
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
                if cells and not is_sep(cells):
                    rows.append(cells)
                j += 1
            i = j
            if rows:
                body.append(table_to_ooxml(rows))
                body.append("<w:p/>")
            continue

        if s.startswith("- "):
            body.append(p("• " + s[2:]))
        elif s:
            body.append(p(s))
        i += 1

    document_xml = f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:document xmlns:w="{NS_W}">
<w:body>
{"".join(body)}
<w:sectPr><w:pgSz w:w="11906" w:h="16838"/><w:pgMar w:top="1440" w:right="1440" w:bottom="1440" w:left="1440"/></w:sectPr>
</w:body>
</w:document>"""

    # Corregir p() que puede haber generado mal
    document_xml = document_xml.replace("<w:r><w:rPr></w:rPr>", "")

    styles_xml = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:styles xmlns:w="%s">
<w:docDefaults><w:rPrDefault><w:rPr><w:sz w:val="22"/><w:szCs w:val="22"/></w:rPr></w:rPrDefault></w:docDefaults>
<w:style w:type="paragraph" w:styleId="Heading1" w:default="0"><w:name w:val="Heading 1"/><w:basedOn w:val="Normal"/><w:pPr><w:sz w:val="28"/></w:pPr></w:style>
<w:style w:type="paragraph" w:styleId="Heading2" w:default="0"><w:name w:val="Heading 2"/><w:basedOn w:val="Normal"/><w:pPr><w:sz w:val="24"/></w:pPr></w:style>
<w:style w:type="paragraph" w:styleId="Heading3" w:default="0"><w:name w:val="Heading 3"/><w:basedOn w:val="Normal"/><w:pPr><w:sz w:val="22"/></w:pPr></w:style>
</w:styles>""" % NS_W

    content_types = """<?xml version="1.0" encoding="UTF-8"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
<Default Extension="xml" ContentType="application/xml"/>
<Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>
<Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/>
<Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/>
<Override PartName="/docProps/app.xml" ContentType="application/vnd.openxmlformats-officedocument.extended-properties+xml"/>
</Types>"""

    rels = """<?xml version="1.0" encoding="UTF-8"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>
<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties" Target="docProps/core.xml"/>
<Relationship Id="rId3" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/extended-properties" Target="docProps/app.xml"/>
</Relationships>"""

    doc_rels = """<?xml version="1.0" encoding="UTF-8"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>
</Relationships>"""

    core = """<?xml version="1.0" encoding="UTF-8"?>
<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties"><dc:title xmlns:dc="http://purl.org/dc/elements/1.1/">Análisis de Seguridad de la Información</dc:title></cp:coreProperties>"""

    app = """<?xml version="1.0" encoding="UTF-8"?>
<Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties"><Application>Python DOCX</Application></Properties>"""

    with zipfile.ZipFile(docx_path, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", content_types)
        z.writestr("_rels/.rels", rels)
        z.writestr("word/document.xml", document_xml)
        z.writestr("word/styles.xml", styles_xml)
        z.writestr("word/_rels/document.xml.rels", doc_rels)
        z.writestr("docProps/core.xml", core)
        z.writestr("docProps/app.xml", app)

    print("Documento Word guardado:", Path(docx_path).absolute())

if __name__ == "__main__":
    base = Path(__file__).parent
    md_file = base / "PLANTILLA_ANALISIS_SEGURIDAD_INFORMACION.md"
    docx_file = base / "PLANTILLA_ANALISIS_SEGURIDAD_INFORMACION.docx"
    if not md_file.exists():
        print("No se encontró:", md_file)
        exit(1)
    md_to_docx(md_file, docx_file)
