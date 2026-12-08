"""Genera los gráficos del informe ejecutivo de Room 404 (SVG vectorial).

Uso (desde la raíz del repositorio):
    python3 -m venv .venv
    .venv/bin/pip install -r informes/requirements.txt
    .venv/bin/python informes/graficos/generar_graficos.py

Salida en informes/graficos/:
    semaforo_postura.svg   indicador de postura de seguridad
    severidad.svg          hallazgos por severidad técnica (CVSS 3.1)
    matriz_riesgo.svg      matriz 5x5 probabilidad x impacto de negocio

Los datos salen del informe técnico (§9) y de la evaluación de riesgo
descrita en la sección 4 del informe ejecutivo.
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyBboxPatch, Rectangle

SALIDA = Path(__file__).resolve().parent

# Paleta de estado (semáforo) y tintas de texto, usadas en todos los gráficos.
COLOR = {
    "Crítico": "#dc3c3d",
    "Alto": "#f18a59",
    "Medio": "#fbb315",
    "Bajo": "#0aac23",
}
TINTA = "#1f2328"
TINTA_SUAVE = "#57606a"
EJE = "#c2c2c2"

plt.rcParams.update({
    "font.family": "Liberation Sans",
    "font.size": 10,
    "text.color": TINTA,
    "axes.labelcolor": TINTA,
    "xtick.color": TINTA,
    "ytick.color": TINTA,
    "svg.fonttype": "none",  # texto real (seleccionable) dentro del SVG
    "svg.hashsalt": "room404",  # salida reproducible
})

# --- Datos ------------------------------------------------------------------
# Distribución reportada en el informe técnico (§2 y §9).
SEVERIDAD = {"Crítico": 2, "Alto": 2, "Medio": 3, "Bajo": 0}

# Riesgos de negocio: (id, probabilidad 1-5, impacto 1-5). Criterios en el informe.
RIESGOS = [
    ("R1", 4, 5),
    ("R2", 5, 5),
    ("R3", 4, 4),
    ("R4", 4, 4),
    ("R5", 4, 3),
]


def nivel(puntaje):
    if puntaje >= 20:
        return "Crítico"
    if puntaje >= 10:
        return "Alto"
    if puntaje >= 5:
        return "Medio"
    return "Bajo"


def guardar(fig, nombre):
    fig.savefig(SALIDA / nombre, format="svg", bbox_inches="tight",
                pad_inches=0.05, metadata={"Date": None})
    plt.close(fig)


def semaforo():
    fig, ax = plt.subplots(figsize=(3.6, 2.3))
    ax.set_xlim(0, 3.6)
    ax.set_ylim(0, 2.3)
    ax.axis("off")
    ax.add_patch(FancyBboxPatch((0.25, 0.75), 3.1, 1.2,
                                boxstyle="round,pad=0,rounding_size=0.25",
                                facecolor="#2b2f33", edgecolor="none"))
    luces = [("Verde", "Aceptable", COLOR["Bajo"]),
             ("Amarillo", "Requiere\natención", COLOR["Medio"]),
             ("Rojo", "Crítico", COLOR["Crítico"])]
    for i, (nombre, texto, color) in enumerate(luces):
        x = 0.8 + i * 1.0
        encendida = nombre == "Rojo"
        ax.add_patch(Circle((x, 1.35), 0.4, facecolor=color,
                            alpha=1.0 if encendida else 0.18,
                            edgecolor="white" if encendida else "none",
                            linewidth=2))
        ax.text(x, 0.45, texto, ha="center", va="center", fontsize=8.5,
                color=TINTA if encendida else TINTA_SUAVE,
                fontweight="bold" if encendida else "normal")
    ax.text(1.8, 2.18, "Calificación global: ROJO (crítica)", ha="center",
            va="center", fontsize=10.5, fontweight="bold")
    guardar(fig, "semaforo_postura.svg")


def severidad():
    fig, ax = plt.subplots(figsize=(3.6, 2.3))
    niveles = list(SEVERIDAD)
    valores = [SEVERIDAD[n] for n in niveles]
    barras = ax.bar(niveles, valores, width=0.6,
                    color=[COLOR[n] for n in niveles], zorder=2)
    for barra, valor in zip(barras, valores):
        ax.text(barra.get_x() + barra.get_width() / 2, valor + 0.08, str(valor),
                ha="center", va="bottom", fontsize=10, fontweight="bold")
    ax.set_ylim(0, 3.6)
    ax.set_yticks([0, 1, 2, 3])
    ax.set_ylabel("N.º de hallazgos", fontsize=9)
    ax.set_title("Hallazgos por severidad técnica (CVSS 3.1)", fontsize=10.5,
                 fontweight="bold", pad=8)
    ax.grid(axis="y", color="#e7e7e7", linewidth=0.8, zorder=0)
    for lado in ("top", "right", "left"):
        ax.spines[lado].set_visible(False)
    ax.spines["bottom"].set_color(EJE)
    ax.tick_params(axis="both", length=0, labelsize=9)
    guardar(fig, "severidad.svg")


def matriz():
    fig, ax = plt.subplots(figsize=(5.6, 4.3))
    for p in range(1, 6):
        for i in range(1, 6):
            puntaje = p * i
            ax.add_patch(Rectangle((i - 0.5, p - 0.5), 1, 1,
                                   facecolor=COLOR[nivel(puntaje)], alpha=0.35,
                                   edgecolor="white", linewidth=2))
            ax.text(i + 0.4, p - 0.4, str(puntaje), ha="right", va="bottom",
                    fontsize=7, color=TINTA_SUAVE)

    # Agrupa los riesgos que comparten celda para dibujarlos lado a lado.
    celdas = {}
    for rid, p, i in RIESGOS:
        celdas.setdefault((p, i), []).append(rid)
    for (p, i), ids in celdas.items():
        desplazamientos = [0] if len(ids) == 1 else [-0.2, 0.2]
        for rid, dx in zip(ids, desplazamientos):
            ax.add_patch(Circle((i + dx, p + 0.05), 0.19, facecolor=TINTA,
                                edgecolor="white", linewidth=1.5, zorder=3))
            ax.text(i + dx, p + 0.05, rid, ha="center", va="center",
                    fontsize=8, color="white", fontweight="bold", zorder=4)

    ax.set_xlim(0.5, 5.5)
    ax.set_ylim(0.5, 5.5)
    ax.set_aspect("equal")
    ax.set_xticks(range(1, 6), ["1\nInsignif.", "2\nMenor", "3\nModerado",
                                "4\nMayor", "5\nSevero"], fontsize=8)
    ax.set_yticks(range(1, 6), ["1 Rara", "2 Improbable", "3 Posible",
                                "4 Probable", "5 Casi segura"], fontsize=8)
    ax.set_xlabel("Impacto para el negocio", fontsize=9.5, fontweight="bold")
    ax.set_ylabel("Probabilidad", fontsize=9.5, fontweight="bold")
    ax.tick_params(length=0)
    for lado in ax.spines.values():
        lado.set_visible(False)

    leyenda = [Rectangle((0, 0), 1, 1, facecolor=COLOR[n], alpha=0.35)
               for n in COLOR]
    etiquetas = ["Crítico (20–25)", "Alto (10–16)", "Medio (5–9)", "Bajo (1–4)"]
    ax.legend(leyenda, etiquetas, loc="upper left", bbox_to_anchor=(1.02, 1.0),
              frameon=False, fontsize=8, title="Nivel = P × I",
              title_fontsize=8.5)
    guardar(fig, "matriz_riesgo.svg")


if __name__ == "__main__":
    semaforo()
    severidad()
    matriz()
    print("Gráficos generados en", SALIDA)
