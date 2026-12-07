# Informe Ejecutivo — Auditoría de Seguridad de Room 404

**Para:** Alta gerencia de Room 404 · **De:** Equipo auditor (Roiner · _Compañero_)
**Fecha:** diciembre 2026 · **Clasificación:** Confidencial

> Audiencia sin formación técnica. Comunica el riesgo para el negocio. Máx. 5 páginas sin portada.
> Exportar a PDF para la entrega (`informe_ejecutivo.pdf`). **Lidera: Compañero.**

---

## 1. Portada
*(Portada: logo, "Informe Ejecutivo — Auditoría de Seguridad", Room 404, equipo auditor, fecha, "Confidencial".)*

---

## 2. Resumen ejecutivo

Room 404 nos contrató para evaluar la seguridad de su plataforma de reservas de hotel, actuando
como atacantes externos sin información interna (auditoría de "caja negra"). En una ventana corta
de pruebas identificamos **7 debilidades de seguridad**, dos de ellas **críticas**.

**El resultado es grave.** Logramos, actuando como un cliente cualquiera o incluso sin cuenta:
- Tomar el **control total del servidor** de la aplicación.
- Acceder a la **base de datos completa**, incluidos los **datos personales de todos los huéspedes**
  y las **contraseñas de todos los usuarios** (incluida la del administrador).
- Entrar al **panel de administración** sin conocer ninguna contraseña.
- Obtener reservas marcadas como **"pagadas" sin realizar ningún pago**.

**Recomendación general:** la plataforma **no está en condiciones de operar con datos reales** en su
estado actual. Se requiere una intervención de seguridad prioritaria sobre los dos hallazgos
críticos antes de cualquier lanzamiento, seguida de un plan de corrección de 30–60 días.

---

## 3. Postura de seguridad

### Calificación global: 🔴 ROJO — Crítico

Justificación: existen vulnerabilidades que permiten a un atacante tomar control del sistema y
robar todos los datos de clientes con esfuerzo bajo y sin privilegios previos. El riesgo es
inmediato y de alto impacto.

### Distribución de hallazgos por severidad

| Severidad | Cantidad | |
|---|---|---|
| 🔴 Crítico | 2 | ██████ |
| 🟠 Alto | 3 | █████████ |
| 🟡 Medio | 2 | ██████ |
| 🟢 Bajo | 0 | |

### Comparación con el OWASP Top 10 (estándar de la industria)

De las 10 categorías de riesgo más importantes a nivel mundial, Room 404 es vulnerable en **6**:

| Categoría OWASP 2025 | ¿Presente? |
|---|---|
| A01 – Control de acceso roto | ✅ Sí |
| A02 – Fallas criptográficas | ✅ Sí |
| A03 – Inyección | ✅ Sí |
| A04 – Diseño inseguro | ✅ Sí (×2) |
| A05 – Configuración incorrecta | ✅ Sí |
| A07 – Fallas de autenticación | ✅ Sí |

---

## 4. Principales riesgos para el negocio

### Riesgo 1 — Un atacante puede apoderarse de todo el sistema 🔴
- **Escenario:** Cualquier persona que se registre en la web puede subir un archivo malicioso
  disfrazado de "comprobante de pago" y, con él, tomar el control del servidor que aloja la
  aplicación. Desde ahí accede a toda la información y puede alterar o borrar lo que quiera.
- **Impacto:** **Financiero** (interrupción del servicio, costos de recuperación), **reputacional**
  (pérdida de confianza si se difunde), **legal** (responsabilidad por fuga de datos), **operacional**
  (la plataforma puede quedar inutilizable o manipulada).
- **Probabilidad:** Alta · **Nivel de riesgo:** 🔴 Crítico
- **Acción requerida:** Corregir de inmediato la carga de archivos (ver Plan de acción, prioridad 1).

### Riesgo 2 — Robo de los datos personales de todos los huéspedes 🔴
- **Escenario:** Un cliente registrado puede ver las reservas de otros huéspedes (nombre, correo,
  hotel, fechas) simplemente cambiando un número en la dirección web. Además, con el acceso al
  sistema, se obtiene la base de datos completa de clientes.
- **Impacto:** **Legal** (incumplimiento de la Ley 8968 de Protección de Datos de Costa Rica y
  posibles sanciones de la PRODHAB), **reputacional** (una fuga de datos de clientes daña gravemente
  la marca), **financiero** (multas, compensaciones).
- **Probabilidad:** Alta · **Nivel de riesgo:** 🔴 Crítico
- **Acción requerida:** Corregir el control de acceso a las reservas y cifrar/proteger los datos.

### Riesgo 3 — Las contraseñas de los clientes son fáciles de robar 🟠
- **Escenario:** Las contraseñas se guardan con una protección obsoleta (MD5) que se revierte en
  segundos. Si la base de datos se filtra, todas las cuentas quedan expuestas, incluida la de
  administrador. Además, el sistema no bloquea los intentos repetidos de adivinar contraseñas.
- **Impacto:** **Reputacional** y **legal** (robo de cuentas de clientes), **operacional** (suplantación
  de usuarios y del administrador).
- **Probabilidad:** Alta · **Nivel de riesgo:** 🟠 Alto
- **Acción requerida:** Modernizar el almacenamiento de contraseñas y limitar los intentos de acceso.

### Riesgo 4 — Se pueden obtener reservas sin pagar 🟠
- **Escenario:** El sistema permite confirmar una reserva como "pagada" sin validar que el pago
  realmente se haya realizado. Un cliente malicioso obtiene estadías sin desembolsar dinero.
- **Impacto:** **Financiero directo** (pérdida de ingresos, descuadre contable), **operacional**
  (habitaciones bloqueadas por reservas falsas).
- **Probabilidad:** Media · **Nivel de riesgo:** 🟠 Alto
- **Acción requerida:** Integrar y verificar los pagos con una pasarela real antes de confirmar.

### Riesgo 5 — Acceso de administrador sin contraseña 🟠
- **Escenario:** Una debilidad en el inicio de sesión permite entrar directamente como administrador
  escribiendo un texto especial en lugar del correo, sin conocer ninguna contraseña.
- **Impacto:** **Operacional** y **reputacional** (control total de la gestión de hoteles, habitaciones
  y reservas por parte de un atacante).
- **Probabilidad:** Alta · **Nivel de riesgo:** 🟠 Alto
- **Acción requerida:** Corregir la validación del inicio de sesión (consultas seguras).

### Matriz de riesgo (probabilidad × impacto)

| | Impacto Bajo | Impacto Medio | Impacto Alto |
|---|---|---|---|
| **Prob. Alta** | | | 🔴 R1, R2, R3, R5 |
| **Prob. Media** | | | 🟠 R4 |
| **Prob. Baja** | | | |

---

## 5. Plan de acción recomendado

| Prioridad | Acción | Plazo sugerido |
|---|---|---|
| **1 (Crítica)** | Bloquear la ejecución de archivos subidos y validar su tipo | Inmediato (días) |
| **2 (Crítica)** | Corregir el inicio de sesión con consultas seguras | Inmediato (días) |
| **3 (Alta)** | Añadir verificación de propietario en las reservas (evitar fuga de datos) | 2 semanas |
| **4 (Alta)** | Modernizar el guardado de contraseñas y limitar intentos de acceso | 2–4 semanas |
| **5 (Alta)** | Verificar los pagos con pasarela real antes de confirmar reservas | 2–4 semanas |
| **6 (Media)** | Endurecer la configuración del servidor (cabeceras, ocultar versiones, errores) | 4–6 semanas |

**Esfuerzo estimado:** las correcciones críticas son de bajo esfuerzo técnico y alto impacto; se
recomienda abordarlas antes de operar con datos reales.

---

## 6. Conclusión y próximos pasos

Room 404 presenta una **postura de seguridad crítica**: un atacante con conocimientos básicos puede
tomar el control del sistema y acceder a todos los datos de clientes con poco esfuerzo. Los hallazgos
no son teóricos — se demostraron en vivo con pruebas de concepto reproducibles.

**Próximos pasos recomendados:**
1. Atender las dos correcciones críticas de forma inmediata.
2. Ejecutar el plan de acción de 30–60 días para el resto de hallazgos.
3. Realizar una **auditoría de verificación** una vez aplicadas las correcciones.
4. Incorporar revisiones de seguridad en el ciclo de desarrollo para prevenir recurrencias.

Con estas medidas, la plataforma puede pasar de un estado crítico a un nivel de riesgo aceptable
para operar.
