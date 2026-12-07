# Estado del proyecto y tus tareas — Brandon

> **Para:** Brandon (Líder de Negocio / Informe Ejecutivo)
> **De:** Roiner · **Actualizado:** 6 dic 2026
> **Proyecto:** Pentesting de caja negra — Room 404 (`https://room404.iti922.tusandbox.com`)

---

## 📌 Resumen: ¿dónde vamos?

La **parte técnica ya está hecha**. Se auditó Room 404 y se encontraron, explotaron y documentaron
**7 vulnerabilidades en 6 categorías del OWASP Top 10**, incluyendo **2 críticas con RCE** (control
total del servidor). Superamos el mínimo (5 hallazgos de 5 categorías) con creces.

Todo está en el repo con bitácora, capturas y la sesión de ZAP. Ahora falta **tu parte de negocio**
(informe ejecutivo) y los remates finales (PDFs y la defensa).

### Hallazgos encontrados

| ID | Hallazgo | Categoría OWASP | Severidad |
|---|---|---|---|
| V-01 | SQLi en login → entra como admin sin contraseña | A03 Injection | 🔴 Crítico (9.8) |
| V-06 | Subida de archivo → ejecución de código (RCE) | A04 Insecure Design | 🔴 Crítico (9.8) |
| V-02 | Ver reservas de otros huéspedes (IDOR) | A01 Broken Access Control | 🟠 Alto (6.5) |
| V-04 | Fuerza bruta sin bloqueo + contraseñas débiles | A07 Auth Failures | 🟠 Alto (7.5) |
| V-07 | Contraseñas guardadas en MD5 | A02 Cryptographic Failures | 🟠 Alto (7.5) |
| V-05 | Reserva marcada "pagada" sin pagar | A04 Insecure Design | 🟡 Medio (6.5) |
| V-03 | Fuga de versión, cabeceras ausentes, cookie insegura | A05 Security Misconfiguration | 🟡 Medio (5.3) |

---

## ✅ Lo que YA está hecho (no tenés que tocarlo)

- Reconocimiento, explotación y post-explotación completos.
- **Bitácora** con todas las pruebas: `bitacora/lab_notebook.md`.
- **15 capturas** de evidencia: `evidencias/screenshots/`.
- **Sesión de ZAP** con el historial de peticiones: `evidencias/burp_zap/room404.session`.
- **Informe técnico** redactado completo (11 secciones): `informes/informe_tecnico.md`.
- **Informe ejecutivo** — borrador completo ya redactado: `informes/informe_ejecutivo.md`.

---

## ⬜ TUS tareas (Brandon)

### 1. Informe ejecutivo — rematarlo *(tu entregable principal, 30% de la nota)*
El borrador ya está escrito en `informes/informe_ejecutivo.md` con las 6 secciones obligatorias
(resumen, postura de seguridad tipo semáforo, los 5 riesgos de negocio, matriz de riesgo, plan de
acción, conclusión). **Falta:**
- [ ] Revisar y ajustar la redacción a tu estilo.
- [ ] **Reemplazar las tablas/ASCII por GRÁFICOS reales** (el rubro premia esto):
  - Gráfico de barras de severidad (2 críticos, 3 altos, 2 medios).
  - Matriz de riesgo probabilidad × impacto (semáforo).
  - Podés usar Excel, Canva, Google Slides, etc.
- [ ] Armar la **portada**.
- [ ] **Exportar a PDF** (máximo 5 páginas sin portada) → `informes/informe_ejecutivo.pdf`.

### 2. Revisar el informe técnico
- [ ] Leé `informes/informe_tecnico.md` para dominarlo (lo vas a defender también).
- [ ] Sugerí cambios si ves algo mejorable (revisión cruzada).

### 3. Hacé TUS propios commits
> ⚠️ Importante para la nota: el rubro exige **aportes de ambos en Git durante todo el proyecto**.
Cloná el repo y empezá a commitear con tu usuario:
```bash
git clone https://github.com/roinerda/Proyecto-cajanegra-room404.git
cd Proyecto-cajanegra-room404
git config user.name "Brandon ..."      # tu nombre
git config user.email "tu-correo@..."   # tu correo de GitHub
```
Cualquier cambio tuyo (editar el ejecutivo, los gráficos, etc.) hacelo con:
```bash
git add .
git commit -m "describí tu cambio"
git push
```

### 4. Preparar tu parte de la defensa (presencial, 15 min)
- [ ] Vos abrís con el **resumen de la auditoría** (3 min): alcance, metodología y postura de seguridad.
- [ ] Apoyar en la demo en vivo (Roiner explota 2 hallazgos + la cadena de ataque).
- [ ] Prepararte para las preguntas (dominar tanto lo de negocio como lo técnico).

---

## 🗂️ Mapa rápido del repo

```
informes/informe_ejecutivo.md    ← TU trabajo principal
informes/informe_tecnico.md      ← leer para la defensa
bitacora/lab_notebook.md         ← bitácora de todas las pruebas
evidencias/screenshots/          ← 15 capturas
evidencias/burp_zap/             ← sesión de ZAP
tareas_companero.md              ← tus tareas detalladas por fase
```

---

## ⏭️ Qué sigue (lo vemos mañana entre los dos)
- Convertir ambos informes a PDF.
- Gráficos del ejecutivo.
- Ensayar la defensa.
- Llenar las versiones de herramientas en el informe técnico (§4) y la fecha.

Cualquier duda me escribís. ¡Vamos bien, ya lo más pesado está resuelto! 💪
