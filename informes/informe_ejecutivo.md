<div class="portada">
<p class="institucion">Universidad Técnica Nacional<br>Sede San Carlos</p>
<p class="carrera">Ingeniería en Tecnologías de la Información<br>ITI-922 Seguridad de TI II</p>
<p class="proyecto">Pentesting de caja negra — Room 404</p>
<h1 class="titulo">Informe Ejecutivo de Auditoría de Seguridad</h1>
<p class="objetivo">Plataforma de reservas de hotel <code>room404.iti922.tusandbox.com</code></p>
<p class="datos"><strong>Integrantes:</strong> Brandon Campos Méndez · Roiner Durán Araya<br>
<strong>Profesor:</strong> Misael Matamoros Soto<br>
<strong>Fecha de entrega:</strong> pendiente de confirmar</p>
<p class="clasificacion">Documento confidencial</p>
</div>

## 1. Resumen ejecutivo

Evaluamos la seguridad de Room 404, una plataforma web de reservas de hotel, desde la posición de
un atacante externo: sin acceso al código ni al servidor y usando únicamente la dirección pública
del sitio (auditoría de *caja negra*). El objetivo era responder una pregunta concreta: **¿puede
alguien de fuera dañar el negocio o a sus clientes a través de la aplicación?**

La respuesta es sí. Confirmamos **siete debilidades**, todas con evidencia reproducible. Dos son
críticas. Durante las pruebas logramos lo siguiente:

- **Entrar al panel de administración sin conocer ninguna contraseña**, escribiendo un texto
  especial en el campo de correo del inicio de sesión.
- **Ejecutar instrucciones propias dentro del servidor de la aplicación** después de subir un
  archivo disfrazado de "comprobante de pago" con una cuenta de cliente común. Desde ahí leímos
  la configuración de la base de datos y el script con el que se crean las cuentas iniciales,
  incluida la del administrador.
- **Ver reservas de otros huéspedes** (nombre, correo, hotel y fechas) cambiando un número en la
  dirección web.
- **Dejar reservas en estado "pagada" sin haber pagado.**

Ninguno de estos ataques exige conocimientos avanzados ni herramientas costosas. **Recomendación
general:** la plataforma no debería operar con datos reales de clientes hasta corregir los dos
hallazgos críticos. El resto de las correcciones cabe en un plan de 30 a 60 días.

## 2. Postura de seguridad

<div class="fila-graficos">
<img src="graficos/semaforo_postura.svg" alt="Semáforo de postura de seguridad en rojo">
<img src="graficos/severidad.svg" alt="Hallazgos por severidad: 2 críticos, 2 altos, 3 medios, 0 bajos">
</div>

**Calificación global: ROJO.** La damos por tres motivos que comprobamos durante las pruebas:
existen dos caminos independientes para comprometer la aplicación (uno entrega acceso de
administrador y el otro permite ejecutar instrucciones en el servidor); ninguno exige más que
conocimientos básicos; y el primero ni siquiera requiere tener una cuenta. Para salir del rojo
basta con corregir los dos hallazgos críticos. Para llegar al verde hace falta el plan completo
de la sección 5.

La tabla resume los siete hallazgos. Las categorías corresponden al **OWASP Top 10**, la lista de
referencia internacional de riesgos en aplicaciones web. Room 404 presenta problemas en **seis
categorías distintas**, lo que apunta a fallas de diseño generales y no a un error aislado.

| ID | Qué encontramos (en términos de negocio) | Categoría OWASP | Severidad técnica | Riesgo |
|---|---|---|---|---|
| V-01 | Entrar como administrador sin contraseña | Inyección | Crítica (9.8) | R2 |
| V-06 | Subir un archivo que ejecuta instrucciones en el servidor | Diseño inseguro | Crítica (9.9) | R1 |
| V-02 | Ver reservas y datos de otros huéspedes | Control de acceso roto | Media (6.5) | R3 |
| V-04 | Intentos ilimitados de adivinar contraseñas y claves débiles | Fallas de autenticación | Alta (7.5) | R4 |
| V-07 | Contraseñas guardadas con un método obsoleto (MD5) | Fallas criptográficas | Alta (7.5) | R1, R4 |
| V-05 | Reservas marcadas como "pagadas" sin pago | Diseño inseguro | Media (6.5) | R5 |
| V-03 | Versiones expuestas, cabeceras de protección ausentes y cookie de sesión insegura | Configuración incorrecta | Media (5.3) | R4 |

<p class="nota">Severidad técnica según el informe técnico (CVSS 3.1, escala 0–10). Tras la revisión
cruzada, el equipo ajustó las puntuaciones de V-02, V-03 y V-06 y la categorización al OWASP Top
10:2025; esos ajustes ya están aplicados y no cambian la calificación global. La severidad técnica
mide qué tan grave es una falla en sí misma; el riesgo de negocio (secciones 3 y 4) mide qué tan
probable es que se aproveche y cuánto daño causaría a Room 404.</p>

## 3. Principales riesgos para el negocio

Agrupamos los siete hallazgos en cinco riesgos de negocio. En cada uno distinguimos **lo que
demostramos** de **lo que podría ocurrir** si un atacante real lo aprovechara. Los datos de la
plataforma auditada son ficticios (entorno de laboratorio), por lo que ningún cliente real resultó
afectado.

### R1. Un cliente cualquiera puede tomar el control de la aplicación · Crítico
- **Escenario:** alguien crea una cuenta gratuita, hace una reserva y, en lugar del comprobante de
  pago, sube un archivo con instrucciones. El sistema lo guarda y lo ejecuta (V-06).
- **Demostrado:** ejecución de comandos dentro del contenedor de la aplicación con el usuario del
  servidor web, lectura de la configuración de la base de datos y del script de cuentas iniciales,
  donde las contraseñas se guardan con MD5 y la del administrador es "admin" (V-07).
- **Consecuencia potencial:** alteración o borrado de reservas, robo de información de clientes y
  suspensión del servicio, con costos de recuperación y de atención del incidente.

### R2. Acceso al panel de administración sin contraseña · Crítico
- **Escenario:** en la pantalla de inicio de sesión, un texto especial en el campo de correo engaña
  a la base de datos y la aplicación abre la sesión del primer usuario registrado: el
  administrador (V-01). No se necesita cuenta previa.
- **Demostrado:** sesión iniciada como "Administrador" con acceso al panel de gestión de hoteles,
  habitaciones y reservas.
- **Consecuencia potencial:** cambios no autorizados en precios, habitaciones o reservas y pérdida
  de confianza de clientes y socios hoteleros si el incidente se hace público.

### R3. Exposición de datos personales de los huéspedes · Alto
- **Escenario:** un cliente registrado abre el detalle de una reserva y cambia el número que
  aparece en la dirección web. El sistema muestra la reserva sin verificar a quién pertenece (V-02).
- **Demostrado:** con una cuenta sin reservas propias vimos dos reservas ajenas con nombre, correo,
  hotel, habitación, fechas y estado de pago.
- **Consecuencia potencial:** como los números son consecutivos, el mismo método serviría para
  recorrer el resto de reservas. En Costa Rica, la Ley N.° 8968 de Protección de la Persona frente
  al Tratamiento de sus Datos Personales exige medidas de seguridad a quien maneja datos
  personales, y la PRODHAB es la autoridad encargada de supervisarla. Una filtración real podría
  traer consecuencias legales y un daño serio a la reputación. Esta auditoría no evaluó el
  cumplimiento legal.

### R4. Robo de cuentas de clientes y del administrador · Alto
- **Escenario:** el inicio de sesión permite intentos ilimitados y el registro acepta contraseñas
  como "123" (V-04). Las contraseñas se guardan con MD5, un método que hoy se descifra muy rápido
  (V-07), y la cookie de sesión carece de protecciones básicas (V-03).
- **Demostrado:** diez intentos fallidos seguidos sin ningún bloqueo y una cuenta creada con la
  contraseña "123".
- **Consecuencia potencial:** suplantación de clientes y del administrador, reservas hechas o
  canceladas a nombre de terceros y reclamos de los afectados.

### R5. Reservas confirmadas sin cobro · Alto
- **Escenario:** el proceso de reserva ofrece la opción "Confirmar sin pagar" y marca la reserva
  como "pagada" sin comprobar el pago con ningún banco o pasarela (V-05).
- **Demostrado:** reservas registradas como "pagadas" con un archivo cualquiera como comprobante.
- **Consecuencia potencial:** pérdida directa de ingresos, habitaciones bloqueadas por reservas no
  cobradas y descuadres contables.

## 4. Matriz de riesgo

<div class="fila-matriz">
<img src="graficos/matriz_riesgo.svg" alt="Matriz de riesgo 5x5 de probabilidad por impacto">
</div>

Cada riesgo se calificó con dos escalas de 1 a 5 y el nivel resulta de multiplicarlas
(**Riesgo = Probabilidad × Impacto**): **Bajo** de 1 a 4, **Medio** de 5 a 9, **Alto** de 10 a 16
y **Crítico** de 20 a 25.

| Escala | Criterio aplicado |
|---|---|
| Probabilidad 5 | Casi segura: no requiere cuenta y basta una sola acción. |
| Probabilidad 4 | Probable: basta una cuenta gratuita de cliente o una herramienta de uso común. |
| Probabilidad 3 | Posible: requiere encadenar otra debilidad o condiciones adicionales. |
| Impacto 5 | Severo: compromete la cuenta administrativa o la operación completa de la plataforma. |
| Impacto 4 | Mayor: expone datos personales de clientes o permite apropiarse de cuentas. |
| Impacto 3 | Moderado: pérdida económica limitada a transacciones individuales. |

| Riesgo | Probabilidad | Impacto | Nivel | Justificación |
|---|---|---|---|---|
| R2 | 5 | 5 | **Crítico (25)** | Sin cuenta, una sola petición; entrega el control administrativo. |
| R1 | 4 | 5 | **Crítico (20)** | Requiere una cuenta gratuita; da control de la aplicación y sus credenciales. |
| R3 | 4 | 4 | **Alto (16)** | Requiere una cuenta gratuita; expone datos personales de huéspedes. |
| R4 | 4 | 4 | **Alto (16)** | Intentos ilimitados con herramientas comunes; permite apropiarse de cuentas. |
| R5 | 4 | 3 | **Alto (12)** | Opción visible para cualquier cliente; la pérdida se limita a cada reserva. |

## 5. Plan de acción priorizado

| Prioridad | Acción recomendada | Riesgo | Plazo sugerido |
|---|---|---|---|
| 1 | Impedir que los archivos subidos se ejecuten: aceptar solo formatos permitidos, renombrarlos y guardarlos fuera del sitio público. | R1 | Inmediato (días) |
| 2 | Corregir el inicio de sesión para que la base de datos nunca interprete lo que escribe el usuario (consultas preparadas). | R2 | Inmediato (días) |
| 3 | Verificar que cada reserva pertenezca al usuario que la consulta. | R3 | 1–2 semanas |
| 4 | Guardar contraseñas con un método moderno (bcrypt o Argon2), cambiar las contraseñas iniciales y exigir claves robustas. | R1, R4 | 2–4 semanas |
| 5 | Limitar los intentos de inicio de sesión (bloqueo temporal o verificación adicional). | R4 | 2–4 semanas |
| 6 | Marcar una reserva como pagada solo cuando la pasarela de pagos lo confirme. | R5 | 2–4 semanas |
| 7 | Endurecer la configuración: ocultar versiones, activar cabeceras de seguridad y proteger la cookie de sesión. | R4 | 4–6 semanas |

Las dos primeras acciones requieren poco esfuerzo técnico y eliminan los dos caminos hacia el
compromiso total de la aplicación. Recomendamos tratarlas como condición previa para operar con clientes
reales.

## 6. Conclusión y próximos pasos

Room 404 tiene hoy una **postura de seguridad crítica**. No es una conclusión teórica: cada
hallazgo se reprodujo con pruebas controladas, documentadas en el informe técnico. La buena
noticia es que las fallas más graves tienen soluciones conocidas y de bajo costo, y que partes de
la aplicación ya aplican buenas prácticas: el buscador y el panel de administración resistieron
los intentos de acceso indebido.

**Próximos pasos:**

1. Corregir de inmediato los dos hallazgos críticos (prioridades 1 y 2).
2. Ejecutar el resto del plan de acción en un horizonte de 30 a 60 días.
3. Repetir la auditoría sobre la versión corregida para confirmar que las fallas se cerraron.
4. Incorporar revisiones de seguridad en cada nueva versión para que estos errores no reaparezcan.
