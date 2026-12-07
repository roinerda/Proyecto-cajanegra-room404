# Bitácora de pruebas — Room 404

> La bitácora es la **evidencia principal** de que el trabajo fue de caja negra.
> Documentar **mientras ocurre**, no al final. Incluir también las **pruebas fallidas**.
>
> **Formato de cada entrada:** `[AAAA-MM-DD HH:MM]` · prueba · comando/payload · resultado · (archivo de evidencia)
>
> **Ejemplo:** `[2026-11-24 14:35] Payload ' OR '1'='1 en /login → VULNERABLE (login_sqli_01.png)`

---

## Datos del engagement

- **Objetivo:** `https://room404.iti922.tusandbox.com`
- **IP de la caja:** 192.168.56.80
- **Ventana de pruebas:** _(definir)_
- **Cuentas creadas por la pareja:** _(usuario de prueba, sin datos reales)_

---

## Fase 2 — Reconocimiento

| Fecha/Hora | Prueba | Comando / Payload | Resultado | Evidencia |
|---|---|---|---|---|
| `[2026-12-06 21:12]` | Fingerprinting por cabeceras | `curl -sI https://room404.iti922.tusandbox.com` | Servidor **nginx + PHP/8.4.27**. Sesiones por cookie `PHPSESSID`. | recon_headers_01 |
| `[2026-12-06 21:12]` | Fuga de versión | (misma respuesta) | Cabecera `x-powered-by: PHP/8.4.27` expone la versión exacta → candidato A05. | recon_headers_01 |
| `[2026-12-06 21:12]` | Atributos de cookie de sesión | (misma respuesta) | `PHPSESSID` **sin `Secure` ni `HttpOnly`**; `SameSite=Lax`; `Max-Age=2592000` (30 días) → candidato WSTG-SESS. | recon_headers_01 |
| `[2026-12-06 21:12]` | Cabeceras de seguridad | (misma respuesta) | Ausentes: HSTS, CSP, X-Frame-Options, X-Content-Type-Options → candidato A05. | recon_headers_01 |

**Hallazgos candidatos abiertos tras el Paso 1:**
- C-01: Cookie de sesión sin `HttpOnly`/`Secure` (A02/A05, WSTG-SESS).
- C-02: Fuga de versión de software en cabeceras (A05, WSTG-INFO/CONF).
- C-03: Cabeceras de seguridad ausentes (A05).

## Fase 4 — Análisis de vulnerabilidades

| Fecha/Hora | Prueba | Comando / Payload | Resultado | Evidencia |
|---|---|---|---|---|
| | | | | |

## Fase 5 — Explotación

| Fecha/Hora | Prueba | Comando / Payload | Resultado | Evidencia |
|---|---|---|---|---|
| | | | | |

## Fase 6 — Post-explotación

| Fecha/Hora | Prueba | Comando / Payload | Resultado | Evidencia |
|---|---|---|---|---|
| | | | | |

---

## Registro de responsables

| Integrante | Entradas / pruebas aportadas |
|---|---|
| Roiner | |
| Compañero | |
