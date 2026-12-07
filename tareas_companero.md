# Tareas del Compañero — Proyecto 2 Pentesting (Room 404)

> **Rol:** Líder de Negocio / Informe Ejecutivo
> **Objetivo auditado:** `https://room404.iti922.tusandbox.com` (reservas de hotel)
> **Tu mitad del 50/50.** Ambos prueban juntos, pero vos *coordinás* estas fases y entregables.

---

## Resumen de lo que te toca a vos

| Área | Responsabilidad |
|---|---|
| **Fases PTES que lideras** | 1 (Pre-engagement), 3 (Threat Modeling), 6 (Post-explotación) |
| **Entregable principal** | `informe_ejecutivo.pdf` completo (30 % de la nota) |
| **Secciones del informe técnico** | 10 (Conclusiones y recomendaciones) y 11 (Anexos) |
| **En la defensa (15 min)** | Resumen de auditoría + postura de seguridad (los primeros 3 min) |
| **Herramientas que dominás** | Calculadora CVSS, matriz de riesgo, gráficos, CyberChef |

Tu mitad concentra **30 puntos del rubro** (Enfoque de negocio 15 + Calidad ejecutiva 15). Si lo hacés bien, levantás mucho la nota.

---

## Fase 1 — Pre-engagement (vos lideras)

**Producto:** documento de alcance y reglas de engagement.

- [ ] Redactar el **documento de alcance** sacado del enunciado:
  - En alcance: SOLO Room 404, vía su URL HTTPS.
  - Fuera de alcance: las otras 7 apps, el proxy, Docker, el SO, la VM.
  - Prohibido: DoS, salir del contenedor, consola de la VM, pedir ayuda a los autores.
- [ ] Definir la **ventana de pruebas** (fechas/horas en que van a trabajar).
- [ ] Listar las **cuentas** que van a crear por el registro de la app.
- [ ] Anotar **suposiciones y limitaciones** (ej. caja negra, sin acceso al código).

---

## Fase 3 — Threat Modeling (vos lideras)

**Producto:** matriz de activos vs. amenazas + diagrama de superficie de ataque.

- [ ] Identificar los **activos críticos** de un hotel:
  - Reservas de huéspedes, datos personales (nombre, correo, teléfono), datos de pago, cuentas de administrador, disponibilidad de habitaciones.
- [ ] Armar la **matriz activos vs. amenazas** (qué amenaza del OWASP Top 10:2025 afecta a cada activo).
- [ ] Priorizar amenazas por probabilidad × impacto.
- [ ] Hacer el **diagrama de superficie de ataque** (puntos de entrada: login, registro, búsqueda, reserva, panel admin, API). Podés usar draw.io, Excalidraw o Mermaid.

---

## Fase 6 — Post-explotación (vos lideras, con apoyo técnico de Roiner)

**Producto:** análisis de impacto por cada hallazgo crítico.

Por cada vulnerabilidad crítica que confirmen, documentá:
- [ ] **Acceso inicial** conseguido.
- [ ] **Escalamiento de privilegios** (¿de usuario normal a admin?).
- [ ] **Datos accesibles** (¿cuántas reservas/huéspedes quedaron expuestos?).
- [ ] **Persistencia** (¿se puede mantener el acceso?).
- [ ] **Cadenas de ataque**: cómo se encadenan varios hallazgos. Incluí un **diagrama** de la cadena.
- [ ] Impacto en **Confidencialidad, Integridad y Disponibilidad** (CIA).

> **Regla:** toda la post-explotación se queda DENTRO del contenedor de Room 404. Nunca intentar salir al anfitrión.

---

## Fase 7 — Informe Ejecutivo (tu entregable estrella, 30 %)

PDF de **máximo 5 páginas sin portada**, para alta gerencia **sin formación técnica**. Estructura obligatoria:

1. [ ] **Portada.**
2. [ ] **Resumen ejecutivo** (1 pág. máx.): qué se auditó, por qué, hallazgos principales y recomendación general.
3. [ ] **Postura de seguridad** (1 pág.): calificación tipo **semáforo** (rojo/amarillo/verde) justificada, distribución de hallazgos por severidad y comparación con el OWASP Top 10.
4. [ ] **Principales riesgos para el negocio** (1–2 pág.): los **5 riesgos más importantes**. Por cada uno:
   - Nombre **no técnico** (ej. "Un cliente puede ver las reservas de otros huéspedes").
   - Escenario de ataque **narrado** (en lenguaje de negocio).
   - Impacto **financiero, reputacional, legal y operacional**.
   - Probabilidad + nivel de riesgo en una **matriz probabilidad × impacto**.
   - Acción requerida.
5. [ ] **Plan de acción recomendado** (1 pág.).
6. [ ] **Conclusión y próximos pasos** (media a 1 pág.).

**Claves de nota (criterios 5 y 6 del rubro = 30 pts):**
- Traducí el riesgo técnico a **plata, ley y reputación** (ej. multas por fuga de datos, pérdida de clientes).
- Diseño **conciso y visual**: semáforo, gráfico de severidad, matriz de riesgo claros.
- **Nada de jerga técnica** innecesaria. No copiar/pegar del informe técnico (eso da 0 % en el criterio 5).

---

## Secciones 10 y 11 del Informe Técnico (tu aporte)

- [ ] **Sección 10 — Conclusiones y recomendaciones** (3–4 pág.): patrones observados, **plan de remediación priorizado** (prioridad, esfuerzo, impacto, plazo) y mejoras de arquitectura.
- [ ] **Sección 11 — Anexos**: glosario, logs, scripts de PoC, cálculos CVSS, bitácora completa y **contribuciones de cada integrante**.

---

## Trabajo compartido con Roiner (ambos)

- [ ] Participar en TODAS las pruebas de explotación (Fases 4–5), no solo en lo tuyo.
- [ ] Documentar tu mitad de los hallazgos en la bitácora **mientras ocurren** (`bitacora/lab_notebook.md`).
- [ ] Hacer **commits frecuentes** con tu usuario de Git durante todo el proyecto (se califica).
- [ ] Redactar la **mitad de las fichas** de vulnerabilidad del informe técnico (si hay 6 hallazgos, 3 los redactás vos).
- [ ] Calcular el **CVSS v3.1/v4.0 con vector** y el **CWE** de tus hallazgos.
- [ ] Revisar de forma cruzada lo que escribió Roiner (y él revisa lo tuyo).

---

## Para la defensa (ambos presentan)

- [ ] Vos abrís con el **resumen de auditoría** (3 min): alcance, metodología y postura de seguridad.
- [ ] Apoyar a Roiner en la demo en vivo (8 min).
- [ ] Prepararte para las **preguntas** (4 min) del profesor y del grupo autor → tenés que dominar tanto lo de negocio como lo técnico.
- [ ] Ensayar sobre una **caja recién levantada** (`vagrant destroy -f && vagrant up`).

---

## Checklist rápido de arranque

- [ ] Clonar el repo que creó Roiner.
- [ ] Configurar tu Git con tu nombre/correo para que los commits salgan a tu nombre.
- [ ] Levantar la caja y verificar que Room 404 abre con candado válido.
- [ ] Instalar/abrir la calculadora CVSS (first.org/cvss/calculator) y CyberChef.
- [ ] Leer el enunciado completo una vez más, enfocándote en el rubro de calificación.
