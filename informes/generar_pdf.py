"""Convierte informes/informe_ejecutivo.md en informes/informe_ejecutivo.pdf.

Uso (desde la raíz del repositorio):
    python3 -m venv .venv
    .venv/bin/pip install -r informes/requirements.txt
    .venv/bin/python informes/graficos/generar_graficos.py   # si cambian los datos
    .venv/bin/python informes/generar_pdf.py

Requiere Google Chrome o Chromium (modo headless) para imprimir el HTML a PDF.
La portada y el contenido salen del mismo archivo Markdown; el estilo está aquí.
"""
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import markdown

INFORMES = Path(__file__).resolve().parent
ORIGEN = INFORMES / "informe_ejecutivo.md"
DESTINO = INFORMES / "informe_ejecutivo.pdf"

CSS = """
@page { size: A4; margin: 2cm 2cm 2cm 2cm;
  @bottom-right { content: "Página " counter(page); font: 8.5pt 'Liberation Sans'; color: #57606a; }
  @bottom-left { content: "Room 404 · Informe Ejecutivo · Confidencial"; font: 8.5pt 'Liberation Sans'; color: #57606a; }
}
@page portada { margin: 0; @bottom-right { content: none; } @bottom-left { content: none; } }
@page :first { counter-reset: page 0; }
html { font: 10.5pt/1.36 'Liberation Serif', serif; color: #1f2328; }
body { margin: 0; }
h1, h2, h3, th, .nota, .portada { font-family: 'Liberation Sans', sans-serif; }
h2 { font-size: 14pt; color: #8b1e1f; border-bottom: 1.5px solid #8b1e1f;
     padding-bottom: 2px; margin: 14px 0 7px; break-after: avoid; }
h2:nth-of-type(4), h2:nth-of-type(5) { break-before: page; margin-top: 0; }
h3 { font-size: 11pt; margin: 12px 0 3px; break-after: avoid; }
p { margin: 0 0 7px; text-align: justify; }
ul, ol { margin: 0 0 7px; padding-left: 20px; }
li { margin-bottom: 2px; text-align: justify; }
h3 + ul { break-inside: avoid; }
code { font-size: 9pt; }
table { width: 100%; border-collapse: collapse; margin: 6px 0 10px;
        font: 8.8pt/1.3 'Liberation Sans', sans-serif; break-inside: avoid; }
th { background: #2b2f33; color: #fff; text-align: left; padding: 4px 6px; }
td { padding: 3.5px 6px; border-bottom: 1px solid #d0d7de; vertical-align: top; }
tr:nth-child(even) td { background: #f6f8fa; }
td:first-child, th:first-child, td:nth-child(4) { white-space: nowrap; }
.nota { font-size: 8.3pt; line-height: 1.35; color: #57606a; text-align: justify; }
.fila-graficos { display: flex; justify-content: space-between; align-items: flex-end;
                 margin: 4px 0 10px; break-inside: avoid; }
.fila-graficos img { width: 48%; }
.fila-matriz { text-align: center; margin: 2px 0 6px; }
.fila-matriz img { width: 80%; }
.portada { page: portada; height: 297mm; box-sizing: border-box; padding: 34mm 24mm 24mm;
           display: flex; flex-direction: column; text-align: center;
           border-top: 14mm solid #8b1e1f; break-after: page; }
.portada p { text-align: center; }
.institucion { font-size: 17pt; font-weight: bold; margin-bottom: 4mm; }
.carrera { font-size: 12pt; color: #57606a; }
.proyecto { font-size: 13pt; margin-top: 38mm; color: #8b1e1f; font-weight: bold; }
.titulo { font-size: 26pt; line-height: 1.2; margin: 4mm 0 6mm; }
.objetivo { font-size: 11pt; color: #57606a; }
.datos { margin-top: auto; font-size: 11.5pt; line-height: 1.7; }
.clasificacion { margin-top: 10mm; font-size: 9.5pt; letter-spacing: 2px;
                 text-transform: uppercase; color: #8b1e1f; font-weight: bold; }
"""


def buscar_chrome():
    for nombre in ("google-chrome", "chromium", "chromium-browser", "chrome"):
        ruta = shutil.which(nombre)
        if ruta:
            return ruta
    sys.exit("No se encontró Google Chrome ni Chromium en el PATH.")


def main():
    cuerpo = markdown.markdown(ORIGEN.read_text(encoding="utf-8"),
                               extensions=["tables"])
    html = (f'<!DOCTYPE html><html lang="es"><head><meta charset="utf-8">'
            f'<base href="{INFORMES.as_uri()}/">'
            f"<title>Informe Ejecutivo — Room 404</title><style>{CSS}</style>"
            f"</head><body>{cuerpo}</body></html>")
    with tempfile.TemporaryDirectory() as tmp:
        pagina = Path(tmp) / "informe_ejecutivo.html"
        pagina.write_text(html, encoding="utf-8")
        subprocess.run([buscar_chrome(), "--headless", "--disable-gpu",
                        "--allow-file-access-from-files", "--no-pdf-header-footer",
                        f"--print-to-pdf={DESTINO}", pagina.as_uri()],
                       check=True, capture_output=True)
    print("PDF generado:", DESTINO)


if __name__ == "__main__":
    main()
