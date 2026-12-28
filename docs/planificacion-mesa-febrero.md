# Planificación hasta la mesa de febrero de 2027

> **Versión:** 0.2.0 (`BORRADOR`, para discutir con el equipo) · **Fecha:** 2026-11-28 (semana 17), con las fechas de ClickUp al 2026-12-28 · **Mantiene:** Perfil 1
> **Objetivo:** llegar a la mesa de examen con el sistema instalado en el Laboratorio, al menos el 90 % del ERS de punta a punta, la documentación que pide la cátedra completa y una presentación ensayada, para apuntar a la nota 10.
> **Seguimiento:** ClickUp, lista "Cronograma y Entregables" (sprints y tareas creados el 28/11/2026). **Si una fecha de este documento difiere de ClickUp, vale ClickUp**; los cambios se registran en la §10. La numeración de los sprints es la de ClickUp: los sprints 1 y 2 fueron los de octubre.

---

## 1. Fechas fijas

| Fecha | Qué | Nota |
| :-- | :-- | :-- |
| lun 22/02 y mar 23/02/2027 | Llamado de la mesa | Fechas del calendario académico 2026-27 (ver supuesto S1) |
| **mié 24/02/2027** | **Cierre firme** | Entregables subidos, `v1.0.0` taggeada en `main`, video de respaldo y láminas en PDF. Después de esta fecha no se toca nada |
| jue 25/02 → mié 03/03/2027 | Mesa de examen (fecha exacta a confirmar) | Presentación de 60 minutos: 20 de exposición, 20 de demo y 20 de preguntas (`docs/presentaciones/final/guion-presentacion.md`) |
| **dom 14/02/2027** | **Congelamiento de código** (code freeze) | Una semana antes del llamado. Desde el lunes 15/02 sólo se mergean correcciones de errores |
| vie 05/02/2027 | Funcionalidad completa (feature complete) | Último día para mergear funciones nuevas en `develop` |
| mar 08/12, vie 25/12, vie 01/01, lun 08 y mar 09/02 | Feriados nacionales | Inmaculada Concepción, Navidad, Año Nuevo y Carnaval 2027 |

**Consistencia del calendario.** Las fechas son coherentes con 2027: el 22/02/2027 es lunes y el 03/03/2027, miércoles. Se asume 2027 para febrero (el pedido dice "2026-27", que es el año académico).

---

## 2. Qué cambió respecto de la planificación vigente

La planificación vigente es el *Cronograma por requerimientos* del ERS (estado al 19/11/2026, semana 16) y las 13 tareas por grupo de requisitos cargadas ese día en ClickUp. Verificado el 28/11/2026 contra `git log`, los PR de los tres repositorios, los `spec.md`/`tasks.md` y ClickUp.

**Se cerró (en `develop` o `main` de Docs desde el 19/11):**

| Qué | Dónde | Efecto |
| :-- | :-- | :-- |
| SPEC-04 Fase C y addendum v1.3.1 (historial por unidad, `reservas_afectadas`, unidades fuera de servicio plegadas) | backend PR #50, frontend PR #34, Docs PR #51 y #53 | PRE-12 completo y la parte de `inventory` de PRE-17. En ClickUp la tarea [PRE-17 · SPEC-04 Fase C](https://app.clickup.com/t/1dfc7p9xce7) sigue en "to do" (desactualizada) |
| SPEC-12 Fase A (API sin caché, sesión del dueño del token) | backend PR #51, frontend PR #35, Docs PR #54 | Corrige la fuga de datos entre pestañas. Falta la Fase B (cierre de sesión en el servidor) |
| SPEC-10 entrega 2 (rediseño de varias pantallas, íconos) | frontend PR #36, Docs PR #55 y #61 | El spec sigue `EN REVISIÓN`: faltan los avales U1…U3. U4 y U5 quedaron resueltos en la v0.25.3 (Docs PR #61), y por U8 lo sólo estético no necesita el aval del perfil dueño |
| SPEC-06 cierre de la Fase A y backend de la Fase B (`crear_notificacion`, endpoints personales) | backend PR #53 y #54, Docs PR #56 y #57 | NOV-04 tiene backend; la campanita del frontend está en el PR #38 (abierto) |
| SPEC-11 bloques A a D (contenedores, CI, código de producción, `deploy/`, guías) | backend y frontend `feat/docker`, `feat/ci`, `feat/produccion`; `docs/instalacion.md` y `docs/operacion.md` | Falta el bloque E (instalación en la máquina del Laboratorio) y CD-02…CD-06 |
| Plan y tareas de la Fase 3 de SPEC-05 (mostrador), enmienda v1.0.3 aprobada | Docs PR #52 y #59 | — |
| Backend de la Fase 3 de SPEC-05 (entrega, devolución y cancelación forzada, migración `0022`) | backend PR #49, mergeado el 30/11 | Falta la pantalla "Gestión de Entregas" del frontend |
| Horario de la sede en las reglas de `loans` (T1.13): el superadministrador ya puede aprobar solicitudes | frontend PR #39, mergeado el 30/11 | Cierra el pedido del Perfil 2 del 25/11 |
| Cronograma por requerimientos, metodología y error de estimaciones en el ERS | Docs PR #43 (mergeado el 21/11) | Base de este documento |

**Se atrasó:**

* **Fase 3 de `loans` (PRE-13 entrega y devolución, cancelación forzada de PRE-17).** El backend (PR #49) estuvo abierto del 25/11 al 30/11 esperando la aprobación de la v1.0.3 de SPEC-05; ya está en `develop`, pero falta la pantalla "Gestión de Entregas". El ERS prometía cerrar "el circuito del carrito de préstamos" al cierre del cuatrimestre: es lo más crítico del plan, porque sin entrega y devolución no hay préstamo completo que mostrar.
* **Fases 4 y 5 de `loans`** (PRE-08 cancelación automática, PRE-11 renovación, PRE-16 calendario maestro, PRE-20 panel docente): sin plan ni tareas. PRE-20 sigue bloqueado por la falta de un modelo de asignaturas (N1 del análisis de estado).
* **Perfil 1:** USR-06…09, GLO-05 y la delegación temporal siguen sin spec (sólo ADR-022). SPEC-12 Fase B sin código. SPEC-09 deja abierta DT-33 hasta que `spaces` (H1) y el portal (H3) lean el horario por sede.
* **Despliegue (SPEC-11 bloque E):** el plan de cierre del ERS promete pruebas en la máquina del Laboratorio "desde diciembre"; dependen de P-01 y P-02 (máquina y red, a responder por la referente) y de P-03 y P-04 (dominio y equipo de operación, a decidir por el equipo), todas sin respuesta registrada.
* **`main` de backend y frontend sigue en el 08/10/2026** (PR #8 y #5). Todo lo hecho desde entonces está sólo en `develop`. Hay que hacer una entrega a `staging` y `main` antes del piloto.
* **SPEC-08 (`spaces`):** 18 tareas en `[ ]` en `tasks.md` (Fases 1 a 5). Algunas parecen hechas según el análisis del 12/11 (GLO-04, K1); hay que conciliar el archivo con el código.
* **SPEC-07 (asistente IA):** sin redactar; IA-01…03 siguen en "backlog".

**Es nuevo:**

* Limpieza de la suite de tests: backend PR #52, mergeado el 30/11; frontend PR #37, abierto.
* Docs PR #58 (AC-U20 de SPEC-06 y SPEC-10) y #59 (SPEC-05 v1.0.3 aprobada), mergeados el 30/11, y #61 (SPEC-10 v0.25.3: U4 y U5 resueltos y criterio de U8), mergeado el 01/12.
* La cuarta entrevista agregó el **manual de uso** (comprometido con la referente) y la **instalación en una computadora del Laboratorio** operada por el equipo (no hay servidor de la universidad).
* Las tareas de sprint y de perfil de octubre en ClickUp ("Primer sprint", "Segundo sprint" y las de cada perfil) siguen abiertas con fechas vencidas. No se tocan; los sprints nuevos las reemplazan.

**Qué estimaciones fallaron:**

| Estimación | Planificado | Real al 28/11 | Desvío |
| :-- | :-- | :-- | :-- |
| Fin del desarrollo | semana 15 (12/11) | abierto en la semana 17; con este plan, semana 28 (14/02) | +13 semanas |
| Circuito de préstamo completo | "cierre del cuatrimestre" (ERS, 4.ª entrevista) | backend de la Fase 3 mergeado el 30/11, sin su pantalla; Fases 4 y 5 sin plan | sin cerrar |
| Cobertura del ERS | 80 % para el final | 35 de 47 de punta a punta (74 %) en `develop` al 24/12; 39 de 47 (83 %) con los PR abiertos del Perfil 1 | −6 puntos |
| Despliegue | pruebas en el Laboratorio desde diciembre | spec y código listos; máquina, red y dominio sin definir | en riesgo |
| Seguimiento en ClickUp | fuente del cronograma desde el 19/11 | tres tareas con estado desactualizado a 9 días | sin hábito todavía |

La lección es la misma que registra el ERS: se planificó por actividades y no por entregables verificables, el núcleo (el préstamo) quedó para el final y no se midieron horas. Este plan corrige las tres cosas: sprints con objetivo verificable, el préstamo primero y estimación en ClickUp.

---

## 3. Supuestos

| ID | Supuesto | Si no se cumple |
| :-- | :-- | :-- |
| S1 | El llamado es el 22 y 23/02/2027 y la mesa cae entre el 25/02 y el 03/03/2027. Se toma el 24/02 como cierre firme | Si el llamado implica presentarse el 22/02, el ensayo general pasa al viernes 19/02 y el cierre firme al domingo 21/02 |
| S2 | **Disponibilidad (a confirmar con cada integrante):** unas 10 a 12 horas por semana por persona en los sprints normales; **receso sin compromisos del 23/12 al 03/01**; disponibilidad normal desde el 04/01. Cada integrante avisa en el planning sus exámenes de otras materias y sus vacaciones | Se recorta el alcance por MoSCoW (§4): primero los *Could*, después los *Should*. Nunca se mueve el congelamiento |
| S3 | La referente (Natalia Ader) y el personal del Laboratorio pueden reunirse 45 minutos en la review 3 (vie 05/02, a confirmar) y en la review final (vie 19/02). Las reviews 1 y 2 son simuladas, sólo del equipo | Si no pueden, la review se hace con el video de la demo del sprint y un formulario corto de devolución |
| S4 | El Laboratorio presta la computadora y la red permite salida HTTPS (P-01, P-02 de SPEC-11) antes del 13/01 | Plan B: desplegar con el mismo `compose.prod.yaml` en una notebook del equipo o en un servicio gratuito, publicada con el túnel; la instalación en el Laboratorio se hace en el sprint 4 |
| S5 | El equipo paga el dominio (P-03) y define el equipo de operación (P-04) en el planning del 04/01 | Sin dominio, el túnel usa una URL de prueba del proveedor; el correo real se retrasa |
| S6 | El asistente IA (IA-01…03) es *Could*: se decide en la review 1, el 15/01 (§4.3) | — |
| S7 | Ningún perfil modifica módulos ajenos sin acuerdo explícito (`AGENTS.md` §7). Las reasignaciones propuestas en §5 requieren ese acuerdo | — |

---

## 4. Inventario de lo que falta, priorizado (MoSCoW)

**Must** = sin esto no hay préstamo completo, no hay sistema instalado o no se aprueba. **Should** = sube la cobertura arriba del 85 % y cumple lo pedido por la referente. **Could** = suma si sobra capacidad. **Won't (en esta entrega)** = queda como trabajo futuro, justificado.

### 4.1 Funcionalidad por perfil

| # | Qué | Requisitos | Perfil | MoSCoW | Riesgo | Depende de |
| :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| F1 | Fase 3 de `loans`: mostrador (entrega, devolución, cancelación forzada) y pantalla "Gestión de Entregas" | PRE-13, PRE-17 | P3 | **Must** | Alto: es el corazón de la demo; el backend ya está en `develop` (PR #49) y falta la pantalla | `inventory.marcar_unidad_prestada`/`liberar_unidad` (ya en `develop`) |
| F2 | Campanita real (merge del frontend PR #38) e integración de `crear_notificacion` en `loans` y `spaces` | NOV-04 | P5 (+P3, P4) | **Must** | Medio | F1 para las notificaciones de entrega y devolución |
| F3 | Cancelación automática de órdenes no retiradas (tarea programada) | PRE-08 | P3 (+P1) | **Must** | Medio: necesita la etapa `tareas` del `Dockerfile` (SPEC-11 CD-01, hecho) | F1 |
| F4 | Horario y correo por sede en `spaces` (H1) y en el portal (H3); cierre de DT-33 | GLO-02, GLO-03 | P4, P5 (+P1) | **Must** | Bajo | SPEC-09 (en `develop`) |
| F5 | Renovación de notebooks (T1.14 de SPEC-05) | PRE-11 | P3 | **Should** | Medio | F1 |
| F6 | Alertas de devolución y correo (Fase C de SPEC-06) | NOV-03 | P5 | **Should** | Medio: correo real depende del dominio (S5) | F1, F2, SPEC-11 E-02 |
| F7 | Calendario maestro de préstamos | PRE-16 | P3 (+P2, propuesta) | **Should** | Medio: P3 está sobrecargado | F1 |
| F8 | Llamados de atención, faltas y suspensión automática; claves de sanciones en el panel | USR-09, GLO-03 | P1 | **Should** | Medio: reglas sin validar (N2) | Respuesta de la referente a la pregunta 2 de `MEMORY.md` §6; spec nuevo |
| F9 | Delegación temporal del Superadministrador con vencimiento | GLO-01 | P1 | **Should** | Bajo | Spec nuevo (ADR-022 g) |
| F10 | Cierre de sesión en el servidor (SPEC-12 Fase B) | seguridad (USR-01) | P1 | **Should** | Bajo | — |
| F11 | Notificaciones de `spaces` (T4 de SPEC-08) y conciliación de `tasks.md` con el código | RES-05, GLO-04 | P4 | **Should** | Bajo | F2 |
| F12 | Panel docente | PRE-20 | P3 | **Should** | Alto: no hay modelo de asignaturas (N1) | Decisión de alcance (§4.3, D3) |
| F13 | Historial de actividad unificado y logs de auditoría global | USR-07, USR-08 | P1 | **Could** | Medio | Historiales parciales existentes |
| F14 | Anotaciones privadas del administrador | GLO-05 | P1 | **Could** | Bajo | — |
| F15 | Asistente conversacional mínimo (consulta por API con la sesión del usuario) | IA-01…03 | P5 | **Could** (se decide el 15/01) | Alto: sin spec, sin proveedor elegido, costo | SPEC-07; F1 |
| F16 | Unificar valores de enums (DT-09, DT-19); columna `telefono` `NOT NULL` (DT-34) | — | P4, P1 | **Won't** | — | Riesgo de migración cerca del final |
| F17 | Historial de reparaciones y estadísticas de fallas | futuro (4.ª entrevista) | P2 | **Won't** | — | Requisito futuro acordado con la referente |

**Cobertura esperada** (sobre 47 requisitos, contando ✔ y ◐ como en el análisis de estado): con todos los *Must*, 37 a 38 (≈ 80 %); con los *Should*, 43 a 44 (≈ 92 %); con los *Could*, 47. Recontar en cada review (tarea de P1).

### 4.2 Calidad, despliegue, documentación y presentación

| # | Qué | Perfil | MoSCoW | Riesgo | Depende de |
| :-- | :-- | :-- | :-- | :-- | :-- |
| Q1 | Entorno de pruebas en la máquina del Laboratorio con datos de prueba (SPEC-11 E-01…E-05) | P1 | **Must** | Alto (S4, S5) | P-01…P-05 |
| Q2 | Entrega a `staging` y `main` en backend y frontend; `v0.9.0` el 15/01, `v1.0.0-rc1` el 15/02 y `v1.0.0` el 19/02 | P1 | **Must** | Medio | Pedido explícito del equipo (`AGENTS.md` §7) |
| Q3 | Instalación limpia de producción hecha por otro integrante sólo con `docs/instalacion.md` (E-06) | P2 o P4 | **Must** | Medio | Q1, Q2 |
| Q4 | Revisión y merge de los PR abiertos (frontend #37, #38; los backend #49 y #52 se mergearon el 30/11) | P1 + dueños | **Must** | Medio | — |
| Q5 | Consistencia visual: avales U1…U3 de SPEC-10 (U8: lo sólo estético no necesita aval), pasada final de UI en todas las pantallas (tema claro/oscuro, íconos, estados vacíos, errores, móvil) | P1 + todos | **Must** | Medio: es lo primero que ve el tribunal | SPEC-10 |
| Q6 | Recorrido funcional por rol (`docs/pruebas/recorrido-funcional.md`) y regresión antes de cada review; CI en verde obligatoria | todos | **Must** | Bajo | CI (hecha) |
| Q7 | Datos de ejemplo: inventario real por sede, usuarios de cada rol, órdenes en todos los estados | P2 (+P3, P4) | **Must** | Bajo | F1 |
| Q8 | ERS completo: "Sobre los entregables", manual de uso, cronograma y error de estimaciones con datos reales de ClickUp, presentación visual | P1 (+todos) | **Must** | Bajo | — |
| Q9 | Manual de uso para personal y estudiantes (comprometido con la referente) | P1 + P2 | **Must** | Bajo | F1 (capturas de la versión final) |
| Q10 | Specs al día: SPEC-05, 06, 08, 10, 11 y 12 en `IMPLEMENTADO` con trazabilidad requisito → endpoint → test | dueños | **Should** | Bajo | — |
| Q11 | Accesibilidad básica (contraste, teclado, etiquetas) | P4 + P1 | **Should** | Bajo | Q5 |
| P1–P8 | Carril de la presentación (§7) | todos | **Must** | Alto si se deja para el final | Q1, Q7 |

### 4.3 Decisiones que hay que tomar al principio

| ID | Decisión | Cuándo | Recomendación |
| :-- | :-- | :-- | :-- |
| D1 | Disponibilidad real de cada integrante (S2) | planning, lun 04/01 | Cargarla en ClickUp como capacidad por sprint |
| D2 | Asistente IA: hacerlo (mínimo) o declararlo trabajo futuro | review 1, vie 15/01 | Hacerlo sólo si F1 y F2 están mergeados el 15/01; si no, trabajo futuro con justificación en la lámina 15. Sin él la cobertura llega a ≈ 92 % |
| D3 | PRE-20: modelo mínimo de asignaturas (lista cargada por la administración) o panel por docente sin asignatura | review 1, vie 15/01 | Lista de asignaturas cargada por el admin y elegida por el estudiante; validar con la referente |
| D4 | Reparto de PRE-16 (calendario maestro): P3 hace la API y P2 la pantalla | planning, lun 04/01 | Sí: P2 queda con menos carga desde que cerró SPEC-04 |
| D5 | Dominio y equipo de operación (P-03, P-04 de SPEC-11) | planning, lun 04/01 | Un `.com.ar` pagado entre todos; operación: P1 y un suplente |
| D6 | Pedidos a la referente: máquina y red (P-01, P-02), sanciones (pregunta 2), horario real por sede (pregunta 3), feriados (pregunta 4), datos personales (P-05) | antes del vie 04/12, por correo | Un único correo con las cinco preguntas |

---

## 5. Cómo se trabaja (la planificación y por qué)

### 5.1 Qué se suele hacer en un proyecto final con cliente real

La pregunta "¿qué sería una planificación correcta?" tiene una respuesta bastante estándar en proyectos finales académicos con un cliente:

1. **Iteraciones cortas con fecha fija (sprints de 1 a 2 semanas)**, cada una con un objetivo que se puede mostrar funcionando, no una lista de actividades. Si algo no entra, se saca del sprint; la fecha no se mueve.
2. **El cliente en cada cierre de sprint.** La review es una demo del software real ante quien lo va a usar; de ahí sale la siguiente prioridad. La retro, interna, decide una o dos mejoras de proceso.
3. **Backlog priorizado (MoSCoW o similar)** y una **definición de hecho** escrita, igual para todos.
4. **Desplegar temprano.** Un entorno estable donde el cliente prueba desde el principio evita que la instalación sea un riesgo del último día.
5. **Funcionalidad completa, congelamiento y endurecimiento.** Un corte para funciones nuevas, dos semanas finales sólo para errores, pruebas, documentación y ensayo, y una versión candidata taggeada.
6. **Buffer explícito** (10 a 20 % del tiempo) y un registro de riesgos con plan B.
7. **Medir:** estimar cada tarea, registrar el tiempo real y comparar en cada retro. Eso es lo que permite contar el "error de estimaciones" con datos.
8. **Ensayar la defensa** como una entrega más: guion, demo con datos preparados y plan B, video de respaldo, al menos tres ensayos cronometrados, uno con un tribunal simulado.

### 5.2 Cómo lo aplicamos

* **Sprints de 2 semanas, de lunes a domingo**, con planning el lunes (45 min, por videollamada), una reunión corta de seguimiento los miércoles y viernes (15 min o por mensaje en el canal del equipo), review el viernes de la segunda semana (con el Laboratorio en la 3 y en la final; simulada en la 1 y la 2) y retro inmediatamente después (20 min).
* **Seguimos con Spec-Driven Development dentro de cada sprint:** sin spec `APROBADO` no se escribe código (Constitución, `AGENTS.md` §4). Las funciones nuevas del Perfil 1 (F8, F9) y del Perfil 3 (F5, F7, F12) arrancan con el spec en la primera semana del sprint.
* **ClickUp es la fuente:** cada tarea tiene responsable, fecha, prioridad y **estimación en horas**; se registra el tiempo real al cerrarla. El estado se actualiza en el mismo momento en que se abre o mergea el PR.
* **Límite de trabajo en curso:** cada integrante tiene como máximo un PR abierto de funcionalidad. Los PR se revisan en menos de 48 horas.
* **Buffer:** el receso (23/12–03/01) y el *Could* completo funcionan como amortiguador; además, la semana del 08/02 al 14/02 es sólo estabilización.

### 5.3 Definición de hecho (DoD)

Una tarea de funcionalidad está hecha cuando:

1. Cumple los criterios de aceptación de un spec `APROBADO`, con un test por criterio (`# AC-NN`).
2. CI en verde en backend y frontend (tests, tipos, build); cobertura de lo nuevo ≥ 85 %.
3. La pantalla sigue SPEC-10 (tema claro y oscuro, íconos, estados de carga, vacío y error, ancho de móvil).
4. PR revisado y aprobado por el Perfil 1 (si el PR es del Perfil 1, por otro integrante, de preferencia el dueño del módulo que toca) y, si toca un contrato entre módulos, por el dueño del otro módulo; mergeado en `develop`.
5. Desplegado en el entorno de pruebas y recorrido a mano con el rol que corresponde (`docs/pruebas/recorrido-funcional.md`).
6. `MEMORY.md`, README y `tasks.md` al día; tarea de ClickUp en "listo para demo" con el tiempo real cargado.

Un **sprint** está hecho cuando su objetivo se mostró en la review y la retro registró sus acciones.

### 5.4 Puntos de control (checkpoints)

| Fecha | Checkpoint | Criterio de éxito | Si falla |
| :-- | :-- | :-- | :-- |
| mié 13/01 | Mitad del sprint 3 | Mostrador recorrido a mano y campanita conectada con `loans`; máquina y dominio confirmados | P1 ayuda a P3 y P5 a terminar F1 y F2 antes que nada; activar plan B de S4 |
| vie 15/01 | Review 1 (simulada, sólo el equipo) | Préstamo completo de punta a punta en el entorno de pruebas; `v0.9.0` en `main` | El sprint 4 se dedica a terminarlo; F7, F12 y F15 pasan a *Won't* |
| vie 29/01 | Review 2 (simulada, sólo el equipo) | Cobertura ≥ 80 % en `develop`; errores de la prueba con usuarios clasificados | El sprint 5 va entero a *Should*; F13…F15 a *Won't* |
| vie 05/02 | Funcionalidad completa y review 3 con Natalia (a confirmar) | Todo lo que entra está en `develop`; ≥ 88 % de cobertura | Lo que no entró queda fuera; se documenta como trabajo futuro |
| dom 14/02 | Congelamiento | `develop` listo para `v1.0.0-rc1`; recorrido funcional sin errores bloqueantes | No hay prórroga: lo que falla se saca de la demo |
| vie 19/02 | Review final con el Laboratorio | Instalación limpia hecha; ensayo 3 aprobado; `v1.0.0` | Usar el ensayo general del 22/02 para corregir |
| mié 24/02 | Cierre firme | Todo entregado | — |

---

## 6. Calendario y sprints

| Semana | Fechas | Sprint | Hitos |
| :-- | :-- | :-- | :-- |
| 17 | 23/11 → 29/11 | — (actual) | Este plan; PR abiertos |
| 18 a 20 | 30/11 → 20/12 | — | Trabajo previo al receso: pantalla del mostrador, SPEC-06 Fase C, SPEC-12 a SPEC-15 en PR |
| 21 y 22 | 21/12 → 03/01 | **Receso** (23/12 al 03/01) | Sin compromisos; feriados vie 25/12 y vie 01/01 |
| 23 | 04/01 → 10/01 | **Sprint 3** | Planning lun 04/01 |
| 24 | 11/01 → 17/01 | Sprint 3 | Entorno de pruebas mié 13/01; **review 1 simulada vie 15/01**; `v0.9.0`; reparto final y guion; decisiones D2 y D3 |
| 25 | 18/01 → 24/01 | **Sprint 4** | Empieza la prueba con amigos y gente de medios (hasta el 29/01); borrador de láminas vie 22/01; **ensayo 1 sáb 23/01** |
| 26 | 25/01 → 31/01 | Sprint 4 | Datos y entorno de demo, y **review 2 simulada, vie 29/01** |
| 27 | 01/02 → 07/02 | **Sprint 5** (parte 1) | **Funcionalidad completa, review 3 con Natalia (a confirmar) y ensayo 2, vie 05/02** |
| 28 | 08/02 → 14/02 | Sprint 5 (parte 2, estabilización) | Feriados 08 y 09/02; ERS, manual y recuento final vie 12/02; **congelamiento dom 14/02** |
| 29 | 15/02 → 21/02 | **Cierre** (endurecimiento) | `v1.0.0-rc1` lun 15/02; láminas finales mar 16/02; **ensayo 3 (tribunal simulado) mié 17/02**; video e instalación limpia jue 18/02; `v1.0.0` y **review final vie 19/02** |
| 30 | 22/02 → 28/02 | Cierre y mesa | Llamado 22–23/02; **ensayo general lun 22/02**; **cierre firme mié 24/02**; mesa desde el jue 25/02 |
| 31 | 01/03 → 07/03 | Mesa | Mesa hasta el mié 03/03 |

### Receso · 23/12 → 03/01

Sin compromisos de desarrollo. No cuenta como atraso.

### Sprint 3 · 04/01 → 17/01 · "Préstamo completo y entorno de pruebas"

**Objetivo:** en la review del 15/01 se ve en el entorno de pruebas un préstamo de punta a punta (solicitud → aprobación → entrega → devolución, con su campanita).

| Perfil | Tarea | Criterio de aceptación |
| :-- | :-- | :-- |
| P1 | Entorno de pruebas en la máquina del Laboratorio (SPEC-11 E-01…E-05, CD-02…CD-06) | La URL del dominio responde con TLS; `/health/db` en verde en UptimeRobot; copia diaria cifrada probada con una restauración; aviso de "versión de prueba" visible |
| P1 | Entrega a `staging` y `main` (backend y frontend) | `main` contiene `develop` al 15/01; tag `v0.9.0`; `alembic heads` con una sola cabeza |
| P1 | Spec de sanciones (USR-09) y delegación temporal (GLO-01) en `BORRADOR`; correo a la referente (D6) | Spec presentado al equipo; preguntas enviadas antes del 04/12 |
| P1 | Revisión de los PR abiertos (frontend #37, #38; los backend #49 y #52 ya están mergeados) | Todos revisados en menos de 48 horas; #38 mergeado antes del 09/12 |
| P2 | Cierre de SPEC-04, aval U1 de SPEC-10 e inventario real por sede | SPEC-04 `IMPLEMENTADO`; catálogo real de Ushuaia y Río Grande cargado en el entorno de pruebas |
| P3 | Fase 3 de SPEC-05: mostrador (PRE-13, PRE-17) y "Gestión de Entregas" | Backend mergeado (PR #49, 30/11); pantalla con entrega, devolución y cancelación forzada; tests de AC de la Fase 3 en verde |
| P3 | Cancelación automática de órdenes no retiradas (PRE-08) | Una orden aprobada sin retirar pasa a `no_retirado` al vencer el plazo de `config`; tarea programada en el contenedor `tareas`; test de integración |
| P4 | Horario y correo por sede en `spaces` (H1, T2.1…T2.4) | `spaces` lee `datos_de_sede`; el correo de contacto se muestra ante `ANTICIPACION_INSUFICIENTE`; DT-33 sin lecturas desde `spaces` |
| P5 | Campanita real (frontend PR #38) e integración de `crear_notificacion` en `loans` | La campanita muestra notificaciones reales; aprobar, rechazar, entregar y devolver generan una notificación |
| P5 | Portal con horario por sede (H3) y propuesta para el gate del asistente (D2) | El portal lee `GET /config/sedes`; documento de una página con alcance mínimo, proveedor y costo del asistente para decidir el 15/01 |
| Todos | Review 1 simulada y retro, sólo el equipo (vie 15/01) | Devolución registrada en `MEMORY.md` y en ClickUp |

### Sprint 4 · 18/01 → 31/01 · "Requisitos restantes del núcleo y prueba con usuarios"

**Objetivo:** cobertura ≥ 80 % de punta a punta y gente de afuera del equipo probando el sistema.

| Perfil | Tarea | Criterio de aceptación |
| :-- | :-- | :-- |
| P1 | Cierre de sesión en el servidor (SPEC-12 Fase B) | `POST /auth/logout` invalida el token (AC-126…AC-136); cerrar en una pestaña cierra las copias |
| P1 | Sanciones y suspensión automática (USR-09) y delegación temporal (GLO-01), según el spec aprobado | Criterios del spec nuevo en verde; claves de sanciones en el panel de parámetros |
| P2 | Pantalla del calendario maestro (PRE-16, acuerdo D4) y pasada de UI del catálogo | Vista mensual y semanal por sede sobre la API de P3; revisión SPEC-10 sin observaciones |
| P3 | Renovación de notebooks (PRE-11, T1.14) | Renovar una línea `entregado` propia de una notebook; `422 RENOVACION_NO_PERMITIDA` en los demás casos |
| P3 | API del calendario maestro (PRE-16) y spec de las Fases 4 y 5 | Endpoint con alcance de sede y tests; plan y tareas de las Fases 4 y 5 aprobados |
| P4 | Notificaciones de `spaces` (T4) y conciliación de `tasks.md` de SPEC-08 con el código | Aprobación, rechazo y cancelación notifican; `tasks.md` refleja lo hecho |
| P5 | Alertas de devolución y correo (NOV-03, Fase C de SPEC-06) | Aviso de vencimiento y de demora en la campanita y por correo, con tarea programada |
| Todos | Prueba con amigos y gente de medios audiovisuales (18/01–29/01) | Cada persona recorre un préstamo y una reserva con el manual; lo que encuentra queda en ClickUp |
| Todos | Review 2 simulada (vie 29/01): recuento de cobertura y resultados de la prueba | Recuento ≥ 38 de 47; errores clasificados |

### Sprint 5, parte 1 · 01/02 → 07/02 · "Ajustes de la prueba y requisitos de cierre"

**Objetivo:** los errores de la prueba corregidos y los *Should* restantes mergeados el 05/02.

| Perfil | Tarea | Criterio de aceptación |
| :-- | :-- | :-- |
| P1 | Clasificación de errores de la prueba (lun 01/02) y corrección de los de `core`, `users` y `config` | Cada error en ClickUp con prioridad y dueño; los P0 y P1 de P1 cerrados |
| P1 | Historial unificado y auditoría global (USR-07, USR-08) y anotaciones privadas (GLO-05) (*Could*) | Spec y criterios en verde, o pasan a trabajo futuro el 05/02 |
| P2 | Datos de demo completos y estables (Q7) y corrección de errores de `inventory` | Script de semilla reproducible con usuarios de cada rol y órdenes en todos los estados |
| P3 | Panel docente (PRE-20) según la decisión D3 y errores de `loans` | Un docente ve las solicitudes de su asignatura; errores P0 y P1 de `loans` cerrados |
| P4 | Cierre de las Fases pendientes de SPEC-08 y errores de `spaces`; accesibilidad básica (Q11) | Fases de SPEC-08 que entran, `IMPLEMENTADO`; contraste y navegación por teclado revisados |
| P5 | Asistente mínimo (IA-01…03), sólo si D2 fue "sí" | SPEC-07 aprobado y criterios en verde, o lámina de trabajo futuro |
| Todos | Review 3 con Natalia (vie 05/02, a confirmar) y **ensayo 2** (vie 05/02) | Ver §7 |

### Sprint 5, parte 2 · 01/02 → 14/02 · "Funcionalidad completa y estabilización"

**Objetivo:** después del 05/02 no entra nada nuevo; el 14/02 `develop` está listo para ser `v1.0.0-rc1`.

| Perfil | Tarea | Criterio de aceptación |
| :-- | :-- | :-- |
| P1 | ERS completo y manual de uso (con P2) | "Sobre los entregables", manual, cronograma y error de estimaciones con horas de ClickUp; manual con capturas de la versión final |
| P1 | Recuento final de cobertura y specs en `IMPLEMENTADO` | Tabla requisito → endpoint → test al día en cada spec |
| P2 | Regresión completa por rol (recorrido funcional) | Recorrido sin errores bloqueantes en Chrome y Firefox, escritorio y móvil |
| P3 | Estabilización de `loans` (concurrencia, bordes de horario) | Tests de concurrencia en verde 10 de 10 corridas |
| P4 | Pasada final de UI de todas las pantallas (Q5) | Lista de chequeo de SPEC-10 sin observaciones |
| P5 | Estabilización de `notifications` (y del asistente si entró) | Sin notificaciones duplicadas ni perdidas en el recorrido |
| Todos | **Congelamiento** (dom 14/02) | Ver §5.4 |

### Cierre · 15/02 → 24/02 · "Endurecimiento y pulido, sin funcionalidades nuevas"

**Objetivo:** `v1.0.0` instalada en el Laboratorio y la presentación lista. Sólo se mergean correcciones de errores aprobadas por P1.

| Perfil | Tarea | Criterio de aceptación |
| :-- | :-- | :-- |
| P1 | `v1.0.0-rc1` (lun 15/02) y `v1.0.0` (vie 19/02) en `main` | Tags en backend y frontend; notas de versión |
| P2 o P4 | Instalación limpia de producción (SPEC-11 E-06) | Hecha por alguien que no hizo E-03, sólo con `docs/instalacion.md`; las fallas de la guía se corrigen |
| Todos | Corrección de errores P0 y P1 | Cero errores P0 abiertos el 19/02 |
| Todos | Entregables finales (Q8–Q10) | ERS, manual, guías, specs y código en `main`; enlaces en el ERS |
| Todos | Ensayo 3 (mié 17/02) y review final con el Laboratorio (vie 19/02) | Ver §7 |

### Últimos días · 22/02 → 24/02

Ensayo general el lunes 22/02, martes 23/02 de reserva y **cierre firme el miércoles 24/02**: nada más se modifica.

---

## 7. Carril de la presentación

El guion (`docs/presentaciones/final/guion-presentacion.md`), el guion de la demo (`guion-demo.md`) y el banco de preguntas (`preguntas-y-devoluciones.md`) ya existen en estado provisorio. Este carril los lleva a la versión final.

| # | Qué | Responsable | Fecha | Criterio |
| :-- | :-- | :-- | :-- | :-- |
| P1 | Reparto final por integrante y guion completo (sin `[__]`) | P1 | vie 15/01 | Cada integrante sabe qué láminas y qué escena de la demo presenta |
| P2 | Láminas finales con los números reales (cobertura, tests, PR, horas de ClickUp, error de estimaciones) | P5 + P1 | vie 22/01 (borrador), mar 16/02 (final) | 16 láminas + anexo; nadie las lee: las notas son ayuda |
| P3 | Datos de demo y **entorno de demo estable**: la instancia desplegada en el Laboratorio y una copia local en dos notebooks | P2 + P1 | vie 29/01 | Semilla reproducible; la demo corre sin Internet en la notebook de respaldo |
| P4 | **Ensayo 1** (sáb 23/01): guion completo cronometrado, demo parcial | todos | sáb 23/01 | Cada bloque dentro de sus 20 minutos ± 2; lista de mejoras |
| P5 | **Ensayo 2** (vie 05/02): presentación y demo completas en el entorno desplegado, con preguntas cruzadas entre perfiles | todos | vie 05/02 | 60 minutos; cada integrante responde una pregunta de un dominio ajeno |
| P6 | **Video de respaldo** de la demo completa (≤ 15 min), grabado sobre `v1.0.0-rc1` | P3 | jue 18/02 | Video en el pendrive y en Drive; sirve si falla la red o la máquina |
| P7 | **Ensayo 3 con tribunal simulado** (mié 17/02): una o dos personas de afuera (docente, ayudante o compañero de otro equipo) con el banco de preguntas | todos | mié 17/02 | Grabado; devoluciones anotadas en `preguntas-y-devoluciones.md` |
| P8 | Banco de preguntas al día con respuestas consensuadas (incluida la del uso de IA) y plan B de la demo | P1 + dueños | vie 19/02 | Ninguna respuesta con `[__]`; plan B escrito (§8, R6) |
| P9 | Invitación a la referente para que cuente su experiencia (2 minutos) | P1 | vie 05/02 | Confirmada o descartada |
| P10 | **Ensayo general** (lun 22/02): en el aula o con el equipo del día, notebook principal y de respaldo, láminas en PDF en pendrive | todos | lun 22/02 | Todo el material del día probado |

**Plan B de la demo, en orden:** (1) instancia del Laboratorio; (2) copia local en la notebook principal; (3) copia local en la notebook de respaldo; (4) video de respaldo con narración en vivo. Se decide en 30 segundos: si la primera falla, se pasa a la siguiente sin intentar arreglar.

**Qué pesa para pasar de 8 a 10** (según lo que pide la cátedra, `docs/presentaciones/analisis-estado-y-produccion.md` §6): cronograma por requerimientos con su error de estimación explicado, metodología adecuada y justificada, sistema funcionando y desplegado con un usuario real, demo fluida, respuestas cortas y honestas, y que cada integrante muestre su parte.

---

## 8. Riesgos y contingencia

| ID | Riesgo | Prob. | Impacto | Mitigación | Contingencia |
| :-- | :-- | :-- | :-- | :-- | :-- |
| R1 | La pantalla de la Fase 3 de `loans` no se cierra a tiempo (en `develop` desde el 15/12, frontend PR #40; falta el recorrido manual) | Media | Alto | P1 la revisa primero; P3 no abre otro PR hasta mergearla | Sprint 4 dedicado a terminarla; F7, F12 y F15 pasan a *Won't* |
| R2 | El Laboratorio no confirma la máquina o la red (P-01, P-02) | Media | Alto | Correo a la referente con fecha de respuesta | Plan B de S4: notebook del equipo o servicio gratuito con el túnel |
| R3 | Baja disponibilidad en diciembre o enero (exámenes, viajes) | Alta | Medio | Capacidad declarada en cada planning; receso explícito | Recortar por MoSCoW; nunca mover el congelamiento |
| R4 | Sobrecarga del Perfil 3 (cinco requisitos pendientes de `loans`) | Alta | Alto | Reparto D4 (P2 hace la pantalla de PRE-16); P1 revisa rápido | PRE-20 y PRE-16 a trabajo futuro antes que retrasar F1 |
| R5 | Errores graves encontrados en la prueba con usuarios | Media | Medio | Prueba del 18/01 al 29/01; parte 1 del sprint 5 reservada para corregir | Sacar de la demo lo que no se pueda arreglar antes del congelamiento |
| R6 | Falla la demo el día de la mesa (red, máquina, datos) | Baja | Alto | Entorno estable, datos de demo fijos, ensayo general en el lugar | Plan B de §7 |
| R7 | Correo real sin configurar (dominio, SPF/DKIM) | Media | Medio | D5 en el planning del 04/01 | Mostrar el correo en el entorno de pruebas con el proveedor de prueba |
| R8 | Reglas de sanciones sin validar por la referente (N2) | Media | Bajo | Respondidas por la referente el 22/12 (SPEC-13 v1.1.1) | Valores por defecto configurables desde el panel (GLO-03) |
| R9 | Conflictos de migraciones Alembic al mergear varios PR | Media | Medio | Una sola cabeza verificada en cada PR; orden de merge acordado | Rehacer la migración sobre la cabeza vigente |
| R10 | ClickUp vuelve a quedar desactualizado y no hay datos para el error de estimaciones | Alta | Medio | Estado y horas al abrir y mergear cada PR; P1 lo revisa en cada seguimiento | Usar fechas de PR como en el ERS |

---

## 9. Cronograma por requerimientos (semana 17 en adelante)

Mismo formato que el ERS: ◉ = trabajo previsto en esa semana o, hasta la 21, ya hecho. Semana 17 = 23/11/2026; semana 30 = 22/02/2027.

| Requerimiento / Semana | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 | 28 | 29 | 30 | 31 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **Perfil 3** · PRE-13, PRE-17 (mostrador y cancelación forzada; SPEC-05 Fase 3) | ◉ | ◉ | ◉ | ◉ |  |  | ◉ | ◉ |  |  |  |  |  |  |  |
| **Perfil 3** · PRE-08 (cancelación automática) |  |  |  |  |  |  |  | ◉ |  |  |  |  |  |  |  |
| **Perfil 3** · PRE-11 (renovación de notebooks) |  |  |  |  |  |  |  |  | ◉ |  |  |  |  |  |  |
| **Perfil 3 + Perfil 2** · PRE-16 (calendario maestro) |  |  |  |  |  |  |  |  | ◉ | ◉ |  |  |  |  |  |
| **Perfil 3** · PRE-20 (panel docente; según D3) |  |  |  |  |  |  |  |  |  |  | ◉ |  |  |  |  |
| **Perfil 5** · NOV-04 (campanita e integración de `crear_notificacion`) | ◉ | ◉ |  |  |  |  | ◉ | ◉ |  |  |  |  |  |  |  |
| **Perfil 5** · NOV-03 (alertas de devolución y correo; SPEC-06 Fase C) |  |  | ◉ |  |  |  |  |  | ◉ | ◉ |  |  |  |  |  |
| **Perfil 5** · IA-01…IA-03 (se decide el 15/01; SPEC-07 mínimo si se aprueba) |  |  |  |  |  |  |  | ◉ |  |  | ◉ |  |  |  |  |
| **Perfil 4** · GLO-02, GLO-03 (horario y correo por sede en `spaces`; H1) |  |  |  |  |  |  | ◉ | ◉ |  |  |  |  |  |  |  |
| **Perfil 4** · RES-05, GLO-04 (notificaciones de `spaces` y cierre de SPEC-08) |  |  |  |  |  |  |  |  | ◉ | ◉ | ◉ |  |  |  |  |
| **Perfil 2** · cierre de SPEC-04, inventario real y datos de demo |  | ◉ |  |  |  |  | ◉ | ◉ |  | ◉ | ◉ |  |  |  |  |
| **Perfil 1** · despliegue (SPEC-11 bloque E) y entregas a `main` |  |  |  |  |  |  | ◉ | ◉ |  |  |  |  | ◉ |  |  |
| **Perfil 1** · cierre de sesión en el servidor (SPEC-12 Fase B) |  |  | ◉ | ◉ |  |  |  |  | ◉ | ◉ |  |  |  |  |  |
| **Perfil 1** · USR-09 y GLO-01 (sanciones y delegación temporal) |  | ◉ | ◉ | ◉ | ◉ |  |  |  | ◉ | ◉ |  |  |  |  |  |
| **Perfil 1** · USR-07, USR-08, GLO-05 (*Could*) |  |  |  | ◉ | ◉ |  |  |  |  |  | ◉ |  |  |  |  |
| **Transversal** · receso (21 y 22) y prueba con usuarios (25 y 26) |  |  |  |  | ◉ | ◉ |  |  | ◉ | ◉ |  |  |  |  |  |
| **Transversal** · consistencia visual (SPEC-10) y accesibilidad |  | ◉ |  |  |  |  |  |  |  | ◉ | ◉ | ◉ |  |  |  |
| **Transversal** · estabilización, regresión y corrección de errores |  |  |  |  |  |  |  |  |  |  | ◉ | ◉ | ◉ |  |  |
| **Transversal** · documentación (ERS completo, manual de uso, specs cerrados) |  |  |  |  | ◉ | ◉ |  |  |  | ◉ | ◉ | ◉ | ◉ |  |  |
| **Transversal** · reviews y retros (con el Laboratorio, en la 27 y la 29) |  |  |  |  |  |  |  | ◉ |  | ◉ | ◉ |  | ◉ |  |  |
| **Transversal** · presentación (guion, láminas, video, ensayos) |  |  |  |  |  |  |  | ◉ | ◉ | ◉ | ◉ | ◉ | ◉ | ◉ |  |
| **Hitos** · funcionalidad completa (27), congelamiento (28), cierre firme y mesa (30, 31) |  |  |  |  |  |  |  |  |  |  | ◉ | ◉ |  | ◉ | ◉ |

---

## 10. Registro de cambios de este plan

| Fecha | Versión | Cambio |
| :-- | :-- | :-- |
| 2026-12-28 | 0.2.0 | Las fechas pasan a ser las de ClickUp: receso del 23/12 al 03/01, sprint 3 desde el 04/01, funcionalidad completa el 05/02, congelamiento el 14/02, `v1.0.0-rc1` el 15/02 y `v1.0.0` el 19/02. Los sprints toman la numeración de ClickUp (el 1 de la versión anterior es ahora el 3), las reviews 1 y 2 son simuladas y el piloto del Laboratorio se reemplaza por la prueba con amigos y gente de medios. La §2 queda como foto del 28/11 |
| 2026-12-01 | 0.1.1 | Al día con los merges del 30/11 y 01/12: backend #49 y #52, frontend #39, Docs #59 y #61. La Fase 3 de `loans` pasa a depender sólo de su pantalla; SPEC-10 queda con los avales U1…U3 (U8 sin aval por ser sólo estético); la definición de hecho aclara quién aprueba los PR del Perfil 1 |
| 2026-11-28 | 0.1.0 | Versión inicial (`BORRADOR`), con los sprints cargados en ClickUp |

**Tareas madre en ClickUp** (etiqueta `plan-febrero`; las subtareas son las tablas de §6 y §7): [Receso](https://app.clickup.com/t/1dfc7p9xwk4) · [Sprint 3](https://app.clickup.com/t/1dfc7p9xwk2) · [Sprint 4](https://app.clickup.com/t/1dfc7p9xwk3) · [Sprint 5, parte 1](https://app.clickup.com/t/1dfc7p9xwk5) · [Sprint 5, parte 2](https://app.clickup.com/t/1dfc7p9xwk6) · [Cierre](https://app.clickup.com/t/1dfc7p9xwk7) · [Presentación final](https://app.clickup.com/t/1dfc7p9xwk8).
