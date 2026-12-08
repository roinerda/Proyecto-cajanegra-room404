"""Convierte informes/informe_tecnico.md en informes/informe_tecnico.pdf.

Uso (desde la raíz del repositorio):
    python3 -m venv .venv
    .venv/bin/pip install -r informes/requirements.txt
    .venv/bin/python informes/generar_pdf_tecnico.py

Requiere Google Chrome o Chromium (modo headless) para imprimir el HTML a PDF.
La portada (sección 1) se usa como cubierta; el bloque de metadatos superior del
Markdown se omite en el PDF para no duplicar la portada. El estilo está aquí.
"""
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import markdown

INFORMES = Path(__file__).resolve().parent
ORIGEN = INFORMES / "informe_tecnico.md"
DESTINO = INFORMES / "informe_tecnico.pdf"

CSS = """
@page { size: A4; margin: 1.8cm 1.9cm 1.8cm 1.9cm;
  @bottom-right { content: "Página " counter(page); font: 8.5pt 'Liberation Sans'; color: #57606a; }
  @bottom-left { content: "Room 404 · Informe Técnico · CONFIDENCIAL"; font: 8.5pt 'Liberation Sans'; color: #57606a; }
}
@page portada { margin: 0; @bottom-right { content: none; } @bottom-left { content: none; } }
@page :first { counter-reset: page 0; }
html { font: 10.3pt/1.4 'Liberation Serif', serif; color: #1f2328; }
body { margin: 0; }
h1, h2, h3, h4, th, .portada { font-family: 'Liberation Sans', sans-serif; }
h2 { font-size: 14pt; color: #8b1e1f; border-bottom: 1.5px solid #8b1e1f;
     padding-bottom: 2px; margin: 16px 0 8px; break-after: avoid; break-before: auto; }
h3 { font-size: 11.3pt; color: #2b2f33; margin: 13px 0 4px; break-after: avoid; }
h4 { font-size: 10.3pt; margin: 10px 0 3px; break-after: avoid; }
p { margin: 0 0 7px; text-align: justify; }
ul, ol { margin: 0 0 7px; padding-left: 20px; }
li { margin-bottom: 2px; text-align: justify; }
strong { color: #1f2328; }
hr { border: none; border-top: 1px solid #d0d7de; margin: 10px 0; }

code { font-family: 'Liberation Mono', monospace; font-size: 8.7pt;
       background: #f3f4f6; padding: 0.5px 3px; border-radius: 3px; }
pre { background: #f6f8fa; border: 1px solid #e1e4e8; border-radius: 5px;
      padding: 7px 9px; margin: 6px 0 9px; break-inside: avoid;
      white-space: pre-wrap; word-break: break-word; overflow-wrap: anywhere; }
pre code { background: none; padding: 0; font-size: 8.3pt; line-height: 1.32; color: #24292e; }

table { width: 100%; border-collapse: collapse; margin: 6px 0 11px;
        font: 8.7pt/1.3 'Liberation Sans', sans-serif; break-inside: avoid; }
th { background: #2b2f33; color: #fff; text-align: left; padding: 4px 6px; }
td { padding: 3.5px 6px; border-bottom: 1px solid #d0d7de; vertical-align: top; }
tr:nth-child(even) td { background: #f6f8fa; }

blockquote { margin: 6px 0 9px; padding: 5px 11px; border-left: 3px solid #8b1e1f;
             background: #fbf3f3; color: #3a3a3a; font-size: 9.6pt; break-inside: avoid; }
blockquote p { margin: 0; text-align: left; }

/* Portada (sección 1 del Markdown) usada como cubierta */
.portada { page: portada; height: 297mm; box-sizing: border-box;
           padding: 40mm 26mm 26mm; display: flex; flex-direction: column;
           text-align: center; border-top: 14mm solid #8b1e1f; break-after: page; }
.portada p { text-align: center; margin: 2mm 0; }
.portada hr { width: 55%; margin: 5mm auto; border-top: 1px solid #c2c2c2; }
.portada h1 { font-size: 25pt; line-height: 1.18; color: #8b1e1f;
              border: none; margin: 10mm 0 3mm; }
.portada h2 { font-size: 15pt; color: #2b2f33; border: none; padding: 0;
              margin: 0 0 4mm; }
.portada strong { color: #1f2328; }
"""


def preparar_markdown(texto: str) -> str:
    """Quita el bloque de metadatos superior (duplica la portada) y habilita
    el Markdown dentro del <div> de la portada."""
    # Deja todo desde la sección 1 (portada) en adelante.
    marcador = "## 1. Portada"
    if marcador in texto:
        texto = texto[texto.index(marcador):]
        # Quita el propio encabezado "## 1. Portada" para que la cubierta quede limpia.
        texto = texto.replace(marcador + "\n", "", 1)
    # Habilita el procesado de Markdown dentro del contenedor de la portada.
    texto = texto.replace('<div align="center">', '<div class="portada" markdown="1">', 1)
    return texto


def buscar_chrome():
    for nombre in ("google-chrome", "chromium", "chromium-browser", "chrome"):
        ruta = shutil.which(nombre)
        if ruta:
            return ruta
    sys.exit("No se encontró Google Chrome ni Chromium en el PATH.")


def main():
    fuente = preparar_markdown(ORIGEN.read_text(encoding="utf-8"))
    cuerpo = markdown.markdown(fuente,
                               extensions=["tables", "fenced_code", "md_in_html"])
    html = (f'<!DOCTYPE html><html lang="es"><head><meta charset="utf-8">'
            f'<base href="{INFORMES.as_uri()}/">'
            f"<title>Informe Técnico — Room 404</title><style>{CSS}</style>"
            f"</head><body>{cuerpo}</body></html>")
    with tempfile.TemporaryDirectory() as tmp:
        pagina = Path(tmp) / "informe_tecnico.html"
        pagina.write_text(html, encoding="utf-8")
        subprocess.run([buscar_chrome(), "--headless", "--disable-gpu",
                        "--allow-file-access-from-files", "--no-pdf-header-footer",
                        f"--print-to-pdf={DESTINO}", pagina.as_uri()],
                       check=True, capture_output=True)
    print("PDF generado:", DESTINO)


if __name__ == "__main__":
    main()
