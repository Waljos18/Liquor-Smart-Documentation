# -*- coding: utf-8 -*-
"""Convierte PLANTILLA_ANALISIS_SEGURIDAD_INFORMACION.md a Word (.docx)."""
import re
from pathlib import Path

try:
    from docx import Document
    from docx.shared import Pt
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.enum.table import WD_TABLE_ALIGNMENT
except ImportError:
    print("Instalando python-docx...")
    import subprocess
    subprocess.check_call(["pip", "install", "python-docx", "-q"])
    from docx import Document
    from docx.shared import Pt
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.enum.table import WD_TABLE_ALIGNMENT

def parse_table_line(line):
    """Extrae celdas de una fila de tabla markdown (| a | b | c |)."""
    line = line.strip()
    if not line.startswith("|") or not line.endswith("|"):
        return None
    parts = [c.strip().replace("**", "") for c in line[1:-1].split("|")]
    return parts

def is_separator_row(cells):
    """Indica si la fila es separador |---|---|."""
    if not cells:
        return False
    return all(re.match(r"^\-+$", c) for c in cells)

def add_paragraph_with_bold(doc, text):
    """Añade un párrafo al documento manejando **bold**."""
    if not text.strip():
        return
    p = doc.add_paragraph()
    parts = re.split(r"(\*\*[^*]+\*\*)", text)
    for part in parts:
        if part.startswith("**") and part.endswith("**"):
            run = p.add_run(part[2:-2] + " ")
            run.bold = True
        else:
            p.add_run(part)

def md_to_docx(md_path, docx_path):
    md_path = Path(md_path)
    docx_path = Path(docx_path)
    content = md_path.read_text(encoding="utf-8")
    lines = content.splitlines()

    doc = Document()
    # Estilo por defecto
    style = doc.styles["Normal"]
    font = style.font
    font.name = "Calibri"
    font.size = Pt(11)

    i = 0
    while i < len(lines):
        line = lines[i]
        stripped = line.strip()

        # Encabezado nivel 1
        if stripped.startswith("# ") and not stripped.startswith("## "):
            doc.add_heading(stripped[2:].strip(), level=0)
            i += 1
            continue

        # Encabezado nivel 2
        if stripped.startswith("## ") and not stripped.startswith("### "):
            doc.add_heading(stripped[3:].strip(), level=1)
            i += 1
            continue

        # Encabezado nivel 3
        if stripped.startswith("### "):
            doc.add_heading(stripped[4:].strip(), level=2)
            i += 1
            continue

        # Regla horizontal
        if stripped == "---":
            i += 1
            continue

        # Tabla: reunir todas las filas consecutivas que sean tabla
        if stripped.startswith("|") and stripped.endswith("|"):
            table_rows = []
            j = i
            while j < len(lines) and lines[j].strip().startswith("|") and lines[j].strip().endswith("|"):
                cells = parse_table_line(lines[j])
                if cells and not is_separator_row(cells):
                    table_rows.append(cells)
                j += 1
            i = j

            if table_rows:
                num_cols = max(len(r) for r in table_rows)
                table = doc.add_table(rows=len(table_rows), cols=num_cols)
                table.style = "Table Grid"
                for ri, row_cells in enumerate(table_rows):
                    row = table.rows[ri]
                    for ci, cell_text in enumerate(row_cells):
                        if ci < num_cols:
                            cell = row.cells[ci]
                            cell.text = cell_text.strip()
                            # Primera fila en negrita si parece encabezado
                            if ri == 0 and any(cell_text.strip().startswith("**") for c in row_cells):
                                for p in cell.paragraphs:
                                    for run in p.runs:
                                        run.bold = True
                doc.add_paragraph()
            continue

        # Párrafo normal (incluye listas con -)
        if stripped:
            add_paragraph_with_bold(doc, stripped)
        i += 1

    doc.save(docx_path)
    print(f"Documento guardado: {docx_path.absolute()}")

if __name__ == "__main__":
    base = Path(__file__).parent
    md_file = base / "PLANTILLA_ANALISIS_SEGURIDAD_INFORMACION.md"
    docx_file = base / "PLANTILLA_ANALISIS_SEGURIDAD_INFORMACION.docx"
    if not md_file.exists():
        print(f"No se encontró: {md_file}")
        exit(1)
    md_to_docx(md_file, docx_file)
