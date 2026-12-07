# Informe Técnico — Auditoría de Seguridad de Room 404

**Curso:** ITI-922, Seguridad de TI II · Universidad Técnica Nacional
**Pareja auditora:** Roiner · _(Compañero)_
**Aplicación objetivo:** Room 404 — `https://room404.iti922.tusandbox.com` (reservas de hotel)
**Modalidad:** Caja negra · **Estándares:** PTES · OWASP WSTG v4.2 · OWASP Top 10:2025
**Fecha:** _(pendiente)_

> Extensión objetivo: **15–25 páginas sin anexos.** Responsables entre paréntesis en cada sección.

---

## 1. Portada
_(Logo UTN, título, integrantes, curso, fecha, confidencialidad.)_

## 2. Resumen ejecutivo técnico _(1–2 pág.)_
- Hallazgos por severidad (tabla rápida).
- Los más críticos.
- Conclusión sobre la postura de seguridad.

## 3. Alcance y reglas de engagement _(2–3 pág. · lidera Compañero)_
- Objetivos de la auditoría.
- URL y funcionalidades en alcance.
- Cuentas usadas.
- Técnicas permitidas y prohibidas.
- Ventana de pruebas, limitaciones y suposiciones.

## 4. Metodología _(2–3 pág. · Roiner)_
- PTES y WSTG: cómo se aplicó cada fase.
- Tabla de herramientas:

| Herramienta | Versión | Propósito | Fase PTES |
|---|---|---|---|
| Burp Suite / ZAP | | Proxy interceptor | 2–5 |
| Nmap | | Fingerprinting | 2 |
| SQLMap | | Explotación SQLi | 4–5 |
| ffuf / Gobuster | | Fuzzing de rutas | 2 |
| jwt_tool | | Análisis de JWT | 4 |

## 5. Reconocimiento _(3–5 pág. · Roiner)_
- Mapa de la aplicación.
- Fingerprinting tecnológico.
- Tabla de puntos de entrada:

| ID | Tipo | Ubicación (URL) | Método | Parámetros | Auth requerida |
|---|---|---|---|---|---|
| E01 | | | | | |

- Mecanismos de autenticación y sesión.
- Archivos expuestos.

## 6. Modelado de amenazas _(2–3 pág. · Compañero, con aporte técnico de Roiner)_
- Tabla de activos críticos.
- Vectores de ataque.
- Amenazas priorizadas.
- Diagrama de superficie de ataque.

## 7. Análisis detallado de vulnerabilidades _(8–12 pág.)_

> Reparto: Roiner y Compañero redactan la **mitad de las fichas** cada uno.
> Repetir esta plantilla por cada hallazgo (mínimo 5, de 5 categorías distintas).

### Hallazgo V-01: _(nombre)_ — _(responsable)_
- **a. Clasificación:** categoría OWASP Top 10:2025 · prueba WSTG · CWE · CVSS (puntaje + vector).
- **b. Ubicación:** funcionalidad · URL · parámetro · método HTTP.
- **c. Descripción técnica e impacto técnico.**
- **d. PoC paso a paso** (petición y respuesta HTTP completas + capturas).
- **e. Datos o acceso obtenido** y condiciones de reproducibilidad.
- **f. Remediación:** solución inmediata (workaround) y solución permanente.

### Hallazgo V-02: ...
### Hallazgo V-03: ...
### Hallazgo V-04: ...
### Hallazgo V-05: ...

## 8. Post-explotación _(3–5 pág. · lidera Compañero)_
Por cada hallazgo crítico:
- Acceso inicial.
- Escalamiento de privilegios.
- Persistencia.
- Datos accesibles.
- Impacto en Confidencialidad, Integridad y Disponibilidad.
- Cadenas de ataque **con diagrama**.

## 9. Matriz de vulnerabilidades _(1–2 pág. · Roiner)_

| ID | Nombre | Categoría OWASP | CWE | CVSS | Severidad | Estado |
|---|---|---|---|---|---|---|
| V-01 | | | | | | |

- Gráfico por severidad.
- Gráfico por categoría.

## 10. Conclusiones y recomendaciones _(3–4 pág. · Compañero)_
- Patrones observados.
- Plan de remediación priorizado (prioridad · esfuerzo · impacto · plazo).
- Mejoras de arquitectura.

## 11. Anexos _(Compañero)_
- Glosario.
- Logs relevantes.
- Scripts de PoC.
- Cálculos CVSS.
- Bitácora completa.
- Contribuciones de cada integrante.
