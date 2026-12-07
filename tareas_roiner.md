# Tareas de Roiner — Proyecto 2 Pentesting (Room 404)

> **Rol:** Líder Técnico / Informe Técnico
> **Objetivo auditado:** `https://room404.iti922.tusandbox.com` (reservas de hotel)
> **Tu mitad del 50/50.** Ambos prueban juntos, pero vos *coordinás* estas fases y entregables.

---

## Resumen de lo que te toca a vos

| Área | Responsabilidad |
|---|---|
| **Fases PTES que lideras** | 2 (Recon), 4 (Vulnerability Analysis), 5 (Exploitation) |
| **Entregable principal** | `informe_tecnico.md` → secciones 4–9 (50 % de la nota) |
| **En la defensa (15 min)** | Demostración en vivo de explotación (8 min) |
| **Herramientas que dominás** | Burp Suite / ZAP, SQLMap, ffuf / Gobuster, Nmap, Hydra, jwt_tool, cURL |

Tu mitad concentra el criterio más pesado del rubro: **Análisis de vulnerabilidades y explotación (20 pts)**. Es donde se gana o se pierde el proyecto.

---

## Bloque 0 — Setup (ambos juntos)

- [ ] Levantar la caja: `vagrant up`. Verificar que Room 404 abre con candado válido.
- [ ] Configurar **Burp Suite o ZAP** como proxy interceptor + instalar el certificado CA en el navegador de pruebas.
- [ ] Confirmar que el sistema atacante alcanza `192.168.56.80` (si el DNS no resuelve, editar `/etc/hosts`).
- [ ] Crear el repo Git y la bitácora (`bitacora/lab_notebook.md`).

---

## Fase 2 — Reconocimiento (vos lideras, ambos prueban)

**Producto:** mapa de la aplicación + tabla de puntos de entrada.

- [ ] **Mapear páginas y endpoints**: navegar toda la app con Burp/ZAP capturando el sitemap.
- [ ] **Fuzzing de directorios/archivos**: `ffuf` o `gobuster` → buscar `/admin`, `/api`, `/backup`, `.git`, archivos expuestos.
- [ ] **Fingerprinting tecnológico**: `whatweb`, `nmap -sV`, Wappalyzer, revisar cabeceras HTTP (`Server`, `X-Powered-By`).
- [ ] **Archivos expuestos**: `/robots.txt`, `/sitemap.xml`, `.env`, backups, directorios listables.
- [ ] **Entender autenticación y sesión**: ¿usa cookies o JWT? ¿cómo se comporta el login/registro? ¿hay panel admin?
- [ ] Armar la **tabla de puntos de entrada**: ID, tipo, ubicación, método HTTP, parámetros, autenticación requerida.

---

## Fase 4 — Análisis de vulnerabilidades (ambos, el grueso del trabajo)

Probá **cada funcionalidad** contra las categorías WSTG. Superficie típica de una app de reservas de hotel:

| Funcionalidad | Qué probar | Categoría OWASP probable | WSTG |
|---|---|---|---|
| Ver/editar mi reserva (`?id=` / `/booking/N`) | Cambiar el ID → ver reserva de otro huésped | **A01 Broken Access Control (IDOR)** | AUTHZ |
| Login / registro | `' OR '1'='1`, errores SQL, SQLMap | **A03 Injection (SQLi)** | INPV |
| Login sin bloqueo | Fuerza bruta con Hydra, sin rate-limit | **A07 Auth Failures** | ATHN |
| Panel admin / rutas ocultas | Acceso sin rol, forced browsing | **A01 / A05 Misconfig** | AUTHZ, CONF |
| Token de sesión / JWT | `jwt_tool`, `alg:none`, secreto débil | **A02 Cryptographic Failures** | SESS, CRYP |
| Búsqueda / filtros de habitaciones | Reflected / stored XSS | **A03 / lado cliente** | INPV, CLNT |
| Mensajes de error | Stack traces, versiones, rutas internas | **A05 Security Misconfiguration** | ERRH, CONF |
| Precio / fechas en la reserva | Manipular precio o descuento en la petición | **A04 Insecure Design (lógica de negocio)** | BUSL |

- [ ] Registrar **cada hallazgo candidato** con ubicación y evidencia preliminar.
- [ ] **Meta:** conseguir ≥5 hallazgos de **5 categorías distintas** del OWASP Top 10:2025.
- [ ] Anotar también las **pruebas fallidas** en la bitácora (es evidencia de caja negra).

---

## Fase 5 — Explotación (ambos)

**Producto:** PoC reproducible por vulnerabilidad.

Por cada hallazgo confirmado:
- [ ] Documentar el **payload** exacto.
- [ ] Guardar la **petición y respuesta HTTP completas** (export de Burp/ZAP).
- [ ] Capturas **legibles, con la URL completa visible**, nombradas `[modulo]_[vuln]_[numero].png`.
- [ ] Escribir un **script de PoC** reproducible (Python/cURL) en `evidencias/poc_scripts/`.
- [ ] Verificar que la PoC se puede **reproducir paso a paso** desde cero.

---

## Informe Técnico — secciones que redactás vos (4–9)

PDF de **15–25 páginas sin anexos**. Tus secciones:

4. [ ] **Metodología** (2–3 pág.): PTES + WSTG, cómo se aplicó cada fase, tabla de herramientas (versión, propósito, fase).
5. [ ] **Reconocimiento** (3–5 pág.): mapa de la app, fingerprinting, tabla de puntos de entrada, mecanismos de autenticación/sesión, archivos expuestos.
6. [ ] **Modelado de amenazas** (2–3 pág.): *coordinado con el compañero*, pero integrás la parte técnica.
7. [ ] **Análisis detallado de vulnerabilidades** (8–12 pág.) — **lo más importante**. Por cada hallazgo:
   - a. Clasificación: categoría OWASP Top 10:2025, prueba WSTG, CWE y **puntaje CVSS con su vector**.
   - b. Ubicación: funcionalidad, URL, parámetro, método HTTP.
   - c. Descripción técnica e impacto técnico.
   - d. **PoC paso a paso** con petición/respuesta HTTP completas y capturas.
   - e. Datos o acceso obtenido y condiciones de reproducibilidad.
   - f. Remediación: solución inmediata (workaround) y solución permanente.
8. [ ] **Post-explotación** (3–5 pág.): *lidera el compañero*, vos aportás los detalles técnicos de las cadenas.
9. [ ] **Matriz de vulnerabilidades** (1–2 pág.): tabla consolidada (ID, nombre, categoría, CWE, CVSS, severidad, estado) + gráficos por severidad y por categoría.

> **Reparto de las fichas:** si hay 6 hallazgos, vos redactás 3 completas y el compañero las otras 3. Así el 50/50 queda medible.

---

## Trabajo compartido con el compañero (ambos)

- [ ] Hacer **commits frecuentes** con tu usuario de Git durante todo el proyecto (se califica en el criterio 1).
- [ ] Documentar en la bitácora **mientras pruebas**, no al final.
- [ ] Calcular **CVSS v3.1/v4.0 con vector** y **CWE** de tus hallazgos.
- [ ] Revisión cruzada: vos revisás el informe ejecutivo del compañero y él revisa tus secciones técnicas.

---

## Para la defensa (ambos presentan)

- [ ] Preparar la **demo en vivo** (8 min): explotar al menos **2 hallazgos** + una cadena de ataque, sobre una caja recién levantada.
- [ ] Ensayar con `vagrant destroy -f && vagrant up` para partir del estado limpio.
- [ ] Tener un **plan B** por si una PoC falla en vivo (capturas de respaldo).
- [ ] Prepararte para las **preguntas** (4 min) del profesor y del grupo autor.

---

## Reglas que NO podés romper (del engagement)

- Solo Room 404, vía su URL. Nada de las otras 7 apps, el proxy, Docker, el SO ni la VM.
- Nada de DoS ni dejar la app inutilizable a propósito.
- Nada de salir del contenedor hacia el anfitrión.
- No consultar el material del Proyecto 1 de Room 404 ni pedir ayuda a sus autores.
- Post-explotación solo **dentro del contenedor** de Room 404.

---

## Checklist rápido de arranque

- [ ] Crear el repo privado en GitHub/GitLab y compartirlo con el compañero y el profesor.
- [ ] Armar la estructura de carpetas del enunciado.
- [ ] Configurar Git con tu nombre/correo.
- [ ] Levantar la caja + proxy interceptor funcionando.
- [ ] Hacer el primer barrido de recon y el primer commit el mismo día.
