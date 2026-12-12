# Proyecto 2 — Pentesting de Caja Negra: Room 404

**Curso:** ITI-922, Seguridad de TI II — Universidad Técnica Nacional
**Aplicación objetivo:** Room 404 — `https://room404.iti922.tusandbox.com` (reservas de hotel)
**Modalidad:** Caja negra (perspectiva de atacante externo, sin acceso al código ni al servidor)
**Estándares:** PTES (proceso) · OWASP WSTG v4.2 (pruebas) · OWASP Top 10:2025 (clasificación)

> ⚠️ Repositorio **privado**. Compartido solo con la pareja y el profesor. No incluir credenciales reales ni datos de sistemas fuera de alcance.

---

## Enlaces de la entrega

- **Repositorio Git:** https://github.com/roinerda/Proyecto-cajanegra-room404
- **Video de la defensa:** _(pendiente — pegar aquí el enlace de Google Drive, con permiso «cualquiera con el enlace puede ver»)_
- **Integrantes:** Roiner Durán · Brandon Campos Méndez
- **Aplicación evaluada:** Room 404 — `https://room404.iti922.tusandbox.com` (reservas de hotel)

### Entregables

| Documento | Archivo |
|---|---|
| Informe técnico (PDF) | [`informes/informe_tecnico.pdf`](informes/informe_tecnico.pdf) |
| Informe técnico (Markdown) | [`informes/informe_tecnico.md`](informes/informe_tecnico.md) |
| Informe ejecutivo (PDF) | [`informes/informe_ejecutivo.pdf`](informes/informe_ejecutivo.pdf) |
| Bitácora | [`bitacora/lab_notebook.md`](bitacora/lab_notebook.md) |
| Evidencias (capturas, ZAP, PoC) | [`evidencias/`](evidencias/) |

---

## Integrantes y reparto de roles (50/50)

| | **Roiner Durán** — Líder Técnico | **Brandon Campos Méndez** — Líder de Negocio |
|---|---|---|
| Lidera fases PTES | 2 Recon · 4 Vuln Analysis · 5 Exploitation | 1 Pre-engagement · 3 Threat Modeling · 6 Post-explotación |
| Entregable principal | Informe técnico, secciones 4–9 (50 %) | Informe ejecutivo completo (30 %) + secciones 10–11 técnico |
| Defensa (15 min) | Demo en vivo de explotación (8 min) | Resumen + postura de seguridad (3 min) |

- Tareas detalladas: [`tareas_roiner.md`](tareas_roiner.md) · [`tareas_companero.md`](tareas_companero.md)
- **Ambos** prueban, documentan y hacen commits durante todo el proyecto.

---

## Estructura del repositorio

```
.
├── README.md
├── tareas_roiner.md
├── tareas_companero.md
├── bitacora/
│   └── lab_notebook.md          # Bitácora: evidencia principal del trabajo de caja negra
├── evidencias/
│   ├── screenshots/             # Capturas: [modulo]_[vuln]_[numero].png
│   ├── burp_zap/                # Proyecto de Burp / sesión de ZAP
│   ├── tool_outputs/            # Salidas de nmap, sqlmap, ffuf, etc.
│   └── poc_scripts/             # Scripts de PoC reproducibles
└── informes/
    ├── informe_tecnico.md       # 15–25 pág. (sin anexos)
    ├── informe_tecnico.pdf
    └── informe_ejecutivo.pdf    # Máx. 5 pág.
```

---

## Requisito mínimo

Identificar, explotar y documentar **≥5 vulnerabilidades de 5 categorías distintas** del OWASP Top 10:2025. Los falsos positivos de escáner **no cuentan**.

## Herramientas

- **Obligatorias:** Burp Suite Community o OWASP ZAP · DevTools del navegador · Nmap.
- **Sugeridas:** SQLMap · ffuf/Gobuster · Nikto · WhatWeb · Hydra · cURL · jwt_tool · CyberChef.

## Reglas de engagement (resumen)

- **Solo** Room 404, vía su URL. Fuera de alcance: las otras 7 apps, el proxy, Docker, el SO y la VM.
- Prohibido: DoS, salir del contenedor, consola de la VM, consultar material del Proyecto 1 de Room 404 o pedir ayuda a sus autores.
- Post-explotación solo **dentro del contenedor** de Room 404.

## Entorno

```bash
vagrant up                        # Levanta la caja (192.168.56.80)
vagrant halt                      # La apaga
vagrant destroy -f && vagrant up  # La reconstruye desde cero (estado limpio para la defensa)
```
