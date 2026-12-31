# MEMORY.md — Memoria persistente del proyecto PrestaMeDios

> Estado **vigente** del proyecto: dónde está cada spec, índice de decisiones, deuda técnica abierta y pedidos abiertos entre perfiles. Lo actualizan humanos y agentes de IA al cerrar cada tarea relevante. Entradas nuevas **arriba** dentro de cada sección.
>
> **Qué va dónde.** Este archivo guarda sólo lo vigente y se lee completo al empezar. El detalle se consulta cuando hace falta:
>
> | Archivo | Contenido |
> | :---- | :---- |
> | `docs/decisiones.md` | Texto completo de cada ADR (aquí, §2, sólo el índice) |
> | `docs/coordinacion.md` | Texto completo de los pedidos entre perfiles, abiertos y cerrados (aquí, §5, sólo los abiertos en una línea) |
> | `docs/bitacora.md` | Bitácora, deuda técnica resuelta y snapshots anteriores del estado |
>
> Al cerrar algo, se saca de aquí y se archiva allá (fila de coordinación a `docs/coordinacion.md` §2, deuda resuelta a `docs/bitacora.md` §2). Una fila por ítem y en una línea: los detalles van en el spec o en el archivo de detalle.

> **Última actualización:** 2026-12-28 · Perfil 1 (SPEC-13 v1.2.0: sanciones también para docentes). Antes, ese mismo día · Perfil 1 (fechas de ClickUp, manual de uso, secciones del ERS, datos de la demo final y pruebas de `deploy/`). Antes, el 2026-12-24 · Perfil 1 (SPEC-14 Fase B verificada, prueba de integración de los PR abiertos y recuento del ERS). Antes, ese mismo día · Perfil 1 (SPEC-15 v1.0.1 implementada, en PR borradores). Antes, ese mismo día · Perfil 1 (SPEC-14 Fase C implementada; plan y tareas de SPEC-15 en `BORRADOR`; H1 de SPEC-12 cerrado). Antes, el 2026-12-22 · Perfil 1 (SPEC-09 v1.1.0 en revisión; `docs/perfiles.md` §4 al día). Antes, ese mismo día · Perfil 1 (SPEC-14 v1.0.0 y ADR-032, Docs PR \#70). Antes, ese mismo día · Perfil 1 (respuestas de la referente, Docs PR \#73: SPEC-13 v1.1.1, SPEC-09 v1.1.0 y SPEC-15 v1.0.0). Antes, el 2026-12-15 · Perfil 1 (H2 de SPEC-12 cerrado: vaciar la caché del navegador del Laboratorio queda en `docs/operacion.md` §5.2). Antes, ese mismo día · Perfil 1 (revisión de los pedidos de §5 contra `develop`: 15 cerrados). Antes, ese mismo día · Perfil 1 (reorganización de `MEMORY.md`: ADR, coordinación y bitácora pasan a `docs/`, sin cambios de texto; el historial de esta línea quedó en `docs/bitacora.md` §4). Antes, ese mismo día · Perfil 1 (SPEC-13 implementado en PR borradores apilados sobre SPEC-12 Fase B).

---

## 1\. Estado actual (al 2026-12-15; SPEC-05, 09 y 13 al 2026-12-22; SPEC-11, 12, 14 y 15 al 2026-12-24)

| Ítem | Valor |
| :---- | :---- |
| Próximo hito | Mesa de febrero de 2027: receso del 23/12 al 03/01, funcionalidad completa el 05/02, congelamiento de código el 14/02, cierre firme el 24/02 (`docs/planificacion-mesa-febrero.md` v0.2.0). El cronograma vive en ClickUp: si una fecha difiere, vale ClickUp |
| Cobertura del ERS | Recuento del 2026-12-24: 35 de 47 (74 %) en `develop`; 39 de 47 (83 %) al mergear los PR abiertos del Perfil 1, en `docs/presentaciones/analisis-estado-y-produccion.md` §4.1. La cátedra pide al menos 80 %; la planificación apunta a 90 % |
| Metodología | Scrum (ClickUp) \+ Spec-Driven Development |
| Perfiles | Cinco, según `AGENTS.md` §3 y `docs/perfiles.md` (ADR-017, ADR-018) |
| Constitución | v1.1.0 vigente, **sin ratificación del equipo registrada**. Enmienda 1.1.1 propuesta (ADR-019, ADR-021) |
| Entorno local | Python ≥ 3.11 (validado con 3.12 y 3.14) · PostgreSQL con `btree_gist` (validado con 16 y 18) · base de tests `prestamedios_test` |
| Último conteo de tests | Backend: 963 en `develop` con SPEC-06 Fase C (2026-12-08), 1165 en `feat/auditoria` (SPEC-14 Fase C) y 1199 en `feat/dias-no-habiles` (SPEC-15), los dos del 2026-12-24. Frontend: 268 en `develop` (2026-12-08), 308 en `feat/auditoria` y 317 en `feat/dias-no-habiles`. Con todos los PR abiertos del Perfil 1 juntos (prueba de integración local, 2026-12-24): 1225 y 349 |
| Numeración | `spec-07` reservado para `assistant` (Perfil 5, IA-01…IA-03). La migración `0025` es de SPEC-06 Fase C y la `0026` de SPEC-13 Fase B; la `0027` (Fase A) y la `0028` (Fase C), de SPEC-14, y la `0029`, de SPEC-09 v1.1.0. La `0028` y la `0029` cuelgan las dos de la `0027`, y la `0030`, de SPEC-15, de la `0028`. Al juntarlas, `0029` pasa a colgar de `0028_audit_parametro` y `0030` de `0029_config_contacto_general` (probado el 2026-12-24: una sola cabeza, ida y vuelta de las migraciones) |

### Specs

| Spec | Módulo · Perfil | Estado | Qué falta |
| :---- | :---- | :---- | :---- |
| SPEC-15 | `config` · P1 | `APROBADO` v1.0.1 (2026-12-24), con plan y tareas. Implementado, en PR borradores apilados sobre SPEC-14 Fase C (backend PR \#66, migración `0030`; frontend PR \#49): calendario de feriados, asuetos y cierres por sede; los equipos se retiran y se devuelven sólo en días hábiles (GLO-03, PRE-06) | Merge de los PR; carga de los feriados de 2027 (Z-02); Q-01 a la referente; CD-01 (`loans`) y CD-02 (`spaces`) |
| SPEC-14 | `notes`, `audit` · P1 | `APROBADO` v1.0.1 (2026-12-15, ADR-032). Fase A, anotaciones (GLO-05, migración `0027`), en PR borradores apilados sobre SPEC-13 Fase B (backend PR \#60, frontend PR \#45). Fase B, USR-06 y USR-07, verificada el 2026-12-24: cumplen, salvo que el docente no tiene "Mis Solicitudes" en el menú (arreglo en `fix/menu-docente-solicitudes`). Fase C, auditoría global (USR-08, migración `0028`), en PR borradores apilados sobre la Fase A (backend PR \#65, frontend PR \#48) | Merge de las Fases A y C y del arreglo del menú; CH-01, CH-02 y CH-04…CH-06 (`loans`, `spaces`); Q-01…Q-06 |
| SPEC-13 | `users`, `config`, `core` · P1 | `APROBADO` v1.1.1 (2026-12-22, ADR-030); la v1.2.0 (2026-12-28) se aprueba al mergear su PR: las sanciones alcanzan también a los docentes (backend PR \#68, frontend PR \#53, sobre los de la Fase A). Implementado en PR borradores apilados sobre SPEC-12 Fase B: Fase A, sanciones (USR-09, migración `0024`, backend PR \#58, frontend PR \#43); Fase B, delegación (GLO-01, migración `0026`, backend PR \#59, frontend PR \#44) | CI cuando los PR apunten a `develop`; revisión y merge; confirmar los puntos de §6, pregunta 2 |
| SPEC-12 | sesión por pestaña · P1 | `APROBADO` v1.0.4 (ADR-028). Fase A (API sin caché) en `develop` (backend PR \#51, frontend PR \#35). Fase B (cierre de sesión en el servidor, migración `0023`) en revisión (backend PR \#57, frontend PR \#42) | Merge de la Fase B (recorridos manuales de AC-135 y AC-136 hechos el 2026-12-23) |
| SPEC-11 | despliegue y CI · P1 | `APROBADO` v1.0.0 (ADR-027). Bloques A a D en `develop` (backend PR \#41, \#42 y \#45; frontend PR \#30 y \#31) | Pruebas de `deploy/` con cuentas reales (CD-02…CD-06; copias, restauración y actualización ya probadas con Docker y servicios simulados el 2026-12-28), instalación en el Laboratorio (bloque E), CI obligatoria para mergear (lo que falta de D-05), P-01…P-05 |
| SPEC-10 | consistencia visual · P1 | `EN REVISIÓN` v0.25.3. Entregas 1 y 2 aprobadas y mergeadas (frontend PR \#28, \#36 y \#34) | Cierre del spec |
| SPEC-09 | `config`, `users` · P1 | v1.0.1 `IMPLEMENTADO` (2026-11-18). v1.1.0 `APROBADO` (2026-12-22) e implementada en PR borradores apilados sobre SPEC-13 Fase B (migración `0029`, backend PR \#63, frontend PR \#46): el `ADMIN_LOCAL` edita el horario de su sede (RN-85) y correo general del laboratorio (RN-139) | Revisión y merge de la v1.1.0 y cargar horarios y correos en el panel; H1 (`spaces`) y H3 (portal) para cerrar DT-33; H2 (`loans`) hecho |
| SPEC-08 | `spaces` · P4 | `APROBADO` v1.1.0 (retrospectivo; K1, RES-02 y GLO-04). Implementado con auth y alcance de sede | H1 de SPEC-09, notificaciones (C-N02), K1, conciliar `tasks.md` con el código, Fases 2, 4 y 5 en `BORRADOR` |
| SPEC-06 | `notifications` · P5 | `APROBADO` v1.2.0. Fases A y B `IMPLEMENTADAS` en `develop` (comunicados y portal; campanita y `crear_notificacion`, backend PR \#54, frontend PR \#38). Fase C (correo y alertas, NOV-03, ADR-031, migración `0025`) aprobada e implementada el 2026-12-08 | C-N08 (P1) y C-N09 (P3) para que la Fase C envíe y avise; H3 de SPEC-09; que `loans` y `spaces` llamen a `crear_notificacion` (C-N01, C-N02) |
| SPEC-05 | `loans` · P3 | `APROBADO` v1.0.3. Fases 1 y 2 (solicitar y validar, con aval de alta gama) en `develop`, backend y frontend; horario por sede (T1.13, backend PR \#47, frontend PR \#39). Fase 3 (mostrador) en `develop`: backend PR \#49 (migración `0022`) y pantalla "Gestión de Entregas" (frontend PR \#40, 2026-12-15) | Recorrido manual del mostrador (`ADMIN_LOCAL` y `SUPERADMIN`); versión nueva por los días hábiles (CD-01 de SPEC-15); notificaciones (T2.13, T3.10); renovación (T1.14); Fases 4 y 5 sin plan (PRE-08, PRE-11, PRE-16, PRE-20) |
| SPEC-04 | `inventory` · P2 | `IMPLEMENTADO` v1.3.2 (2026-12-01); v1.4.0, lockers por sede, `APROBADO` (2026-12-29) y sin implementar. Fases A, B y C en `develop` (backend PR \#14, \#24 y \#50; frontend PR \#9, \#13 y \#34). Trazabilidad en §13 | Inventario real por sede, datos de demo y manual de uso |
| SPEC-03 | `users`, `core`, `files` · P1 | `IMPLEMENTADO` v1.1.0 (2026-11-10) | — (K1 y K6 son de otros perfiles, §5) |
| SPEC-02 | integración de seguridad · P1 | `IMPLEMENTADO` v1.0.1 (2026-10-08) | — |
| SPEC-01 | `core`, `users`, `config` · P1 | `IMPLEMENTADO` v1.0.0 (2026-10-07) | — |

**Requisitos sin spec:** Perfil 3, PRE-08, PRE-11, PRE-16 y PRE-20 (Fases 4 y 5 de SPEC-05) · Perfil 5, IA-01…IA-03 (SPEC-07, `assistant` no iniciado).

El snapshot detallado por módulo y rama del 2026-11-10 está en `docs/bitacora.md` §3.

---

## 2\. Decisiones de arquitectura (ADR) — índice

> Texto completo, motivo y estado detallado en `docs/decisiones.md`. Una decisión nueva va **arriba** allá y aquí, con el mismo ID.

| ID | Fecha | Decisión | Estado |
| :---- | :---- | :---- | :---- |
| ADR-032 | 2026-12-15 | SPEC-14: anotaciones `PERSONAL` o `EQUIPO` (GLO-05), USR-06 y USR-07 sin duplicar "Mis solicitudes", y auditoría que une la función `movimientos` de cada módulo (USR-08) | Vigente |
| ADR-031 | 2026-12-08 | SPEC-06 Fase C: correo de los avisos y alertas de vencimiento desde `notifications`, con funciones públicas de `users` (C-N08) y `loans` (C-N09) | Vigente; faltan C-N08 y C-N09 |
| ADR-030 | 2026-12-01 | SPEC-13: sanciones (USR-09) y delegación temporal materializada del Superadministrador (GLO-01) | Vigente; valores actualizados por SPEC-13 v1.2.0 |
| ADR-029 | 2026-11-27 | SPEC-06 v1.1.0 adopta la portada del comunicado (M-02 de SPEC-10) | Vigente; falta sumarla a NOV-02 en el ERS |
| ADR-028 | 2026-11-24 | SPEC-12: API con `no-store`, `sid` en el token y cierre de sesión en el servidor | Vigente |
| ADR-027 | 2026-11-22 | SPEC-11: corre en una computadora del Laboratorio con Docker Compose y Cloudflare Tunnel; lo opera el equipo | Aprobado |
| ADR-026 | 2026-11-18 | Cuarta entrevista: dos versiones del ERS, requisito futuro de reparaciones, USR-02 sin cambios | Vigente |
| ADR-025 | 2026-11-11 | SPEC-09: horario y correo de contacto con una clave por sede; teléfono obligatorio | Aprobada |
| ADR-024 | 2026-11-08 | SPEC-03: API pública de `users`, correo con `smtplib`, archivos en `BYTEA`, renovación deslizante sin refresh token | Vigente |
| ADR-023 | 2026-11-07 | SPEC-06: el correo de los avisos pasa por `notifications`; `crear_notificacion` sin `commit`; campanita por sondeo | Vigente |
| ADR-022 | 2026-11-02 | Reglas de la tercera entrevista: horario por sede, teléfono, sanciones, delegación, renovación de notebooks | Vigente; falta en algunos specs |
| ADR-021 | 2026-10-27 | La documentación se versiona en `Docs-PrestaMeDios` | Vigente; pendiente de ratificar (enmienda 1.1.1) |
| ADR-020 | 2026-10-23 | SPEC-04: `prestado` sólo lo fija `loans`, `baja` terminal, vista reducida del catálogo | Vigente |
| ADR-019 | 2026-10-23 | Enmienda 1.1.1 de la Constitución (aclaraciones de P7.2 y P3.3) | **Propuesta** |
| ADR-018 | 2026-10-23 | El Perfil 1 asume USR-06…09, GLO-05, GLO-06 y el despliegue | Vigente |
| ADR-017 | 2026-10-23 | División del trabajo según `AGENTS.md` §3; `docs/perfiles.md` subordinado | Vigente |
| ADR-016 | 2026-10-08 | ERS separado del README; README técnico por repo | Vigente |
| ADR-015 | 2026-10-08 | Token JWT en `sessionStorage` | Vigente, con renovación deslizante (ADR-024) |
| ADR-014 | 2026-10-08 | SPEC-02 se integra después de la demo del 09/10, sin flag de seguridad | Vigente |
| ADR-013 | 2026-10-07 | Tests de integración con una sesión por request y `TRUNCATE` por test | Vigente |
| ADR-012 | 2026-10-07 | Cobertura con `concurrency = greenlet` | Vigente |
| ADR-011 | 2026-10-07 | Anticipación mínima de solicitud = 24 h (`solicitud.anticipacion_min_horas`) | Vigente |
| ADR-010 | 2026-10-07 | Las cuentas rechazadas se conservan; sin borrado físico de usuarios | Vigente |
| ADR-009 | 2026-10-07 | Sin restricción de dominio de email | Vigente |
| ADR-008 | 2026-10-07 | Resto de decisiones de SPEC-01 (sede, DNI, parámetros, token, sancionados, directorio) | Vigente |
| ADR-007 | 2026-10-07 | JWT HS256 \+ Argon2id; revocación por `token_version` | Vigente |
| ADR-006 | 2026-10-07 | Parámetros globales como catálogo cerrado tipado con bloqueo optimista e historial | Vigente |
| ADR-005 | 2026-10-07 | Kernel compartido `app/core/` | Vigente |
| ADR-004 | 2026-10-06 | Reservas con `EXCLUDE USING gist` | Vigente |
| ADR-003 | 2026-10-05 | SQLAlchemy 2.0 async \+ asyncpg; `NAMING_CONVENTION` común | Vigente |
| ADR-002 | Iteración 4 | Monolito modular por dominio, API-First | Vigente |
| ADR-001 | Iteración 2–3 | Roles `SUPERADMIN`, `ADMIN_LOCAL`, `DOCENTE`, `ESTUDIANTE`; sin "Administrador ICSE" | Vigente |

---

## 3\. Conocimiento de dominio clave

- **Administradores reales:** Natalia Ader (Superadministradora, ambas sedes), Victoria (Admin Local Ushuaia), Facundo (Admin Local Río Grande).  
- **Aprobación:** el estudiante solicita **directo al administrador**; el docente sólo observa y comenta (PRE-20). Ninguna aprobación es automática.  
- **Plazos reglamentarios:** préstamo general ≤ 4 días; notebooks ≤ 15 días (renovación presencial); préstamos especiales/alta gama requieren PDF de aval (PRE-05).  
- **Horario operativo:** el de cada sede (ver "Horario por sede"), con supervisión presencial obligatoria. Los equipos se retiran y se devuelven sólo en **días hábiles**: ni fines de semana, ni feriados, ni asuetos, ni cierres imprevistos (SPEC-15: el calendario está en `config`; `loans` todavía no lo aplica, CD-01).  
- **Anticipación mínima:** toda solicitud de préstamo o reserva se envía con al menos 24 h de antelación (configurable, ADR-011).  
- **Registro:** cualquier email válido; la cuenta queda "Pendiente en aprobación" hasta que un administrador con jurisdicción la valida. Un rechazo conserva la cuenta (ADR-010).  
- **Lockers:** numerados 1–7 por sede. La referente quiere poder agregar más adelante (SPEC-04 v1.4.0, `APROBADO`, sin implementar).  
- **Horario por sede (confirmado en diciembre de 2026):** Ushuaia de 9 a 16 y Río Grande de 10 a 17; se cargan desde el panel. Desde SPEC-09, `config` guarda una clave por sede (`horario.<sede>.*`, ADR-025); las globales `horario.apertura`/`horario.cierre` quedan obsoletas hasta cerrar DT-33.
- **Sanciones (ADR-022, SPEC-13 v1.2.0):** valen para estudiantes y docentes. La devolución demorada y el no retiro son llamado de atención → al 3.º, una falta. Romper o perder un equipo es una falta directa. Con 1 falta el admin evalúa; con 2, suspensión automática de 30 días, que el admin puede levantar antes. Las faltas se reinician con cada año calendario. Cada llamado o sanción se avisa por email.
- **Renovación de notebooks:** presencial (se revisa el equipo en el mostrador) y mediante una nueva solicitud en la app, para dar oportunidad a otros solicitantes.
- **Delegación de Superadministrador:** temporal, sólo a un Admin Local, con duración fijada al delegar (hasta 90 días) y revocable antes.
- **Alta gama:** la piden estudiantes y docentes (estos con regularidad); el aval es el PDF de la resolución del Consejo (CICSE/ICSE).
- **Requisito futuro:** Isla de Digitalización de Archivos Físicos (VHS, S-VHS, Beta, Hi8).

---

## 4\. Deuda técnica abierta

> La deuda resuelta está en `docs/bitacora.md` §2. Al resolver una, se mueve allá con la fecha y el PR.

| ID | Severidad | Descripción | Ubicación | Responsable sugerido |
| :---- | :---- | :---- | :---- | :---- |
| DT-33 | Baja | **Claves globales de horario obsoletas** (SPEC-09 RN-81). Después de `0017_config_sedes`, `horario.apertura` y `horario.cierre` quedan no editables pero se siguen leyendo hasta que `spaces` y el portal adopten `datos_de_sede` o `GET /config/sedes` (H1, H3; `loans` ya no las lee desde el backend PR \#47, H2). Se borran con una migración del Perfil 1 cuando `grep` sobre `develop` no encuentre lectores | `config/seed.py`, `spaces/service.py`, `Frontend-PrestaMeDios/src/features/notifications/services/notificationsApi.ts` | Perfil 1 (tras H1 y H3) |
| DT-34 | Baja | **`usuarios.telefono` admite nulos** (SPEC-09 RN-87, D-16 de SPEC-03). Desde la Fase B toda cuenta nueva tiene teléfono, pero las cargadas antes pueden no tenerlo. Pasar la columna a `NOT NULL` cuando no queden nulos | `users/models.py` | Perfil 1 |
| DT-19 | Baja | Tres estilos de valores de enum: `core` en MAYÚSCULAS (`ACTIVO`), `inventory`/`loans` en minúsculas (`disponible`, `pendiente`), `spaces` capitalizados (`Pendiente`). Requiere decisión del equipo antes de unificar | Varios módulos | Equipo |
| DT-20 | Alta | **Parcial (2026-10-23, SPEC-04):** `inventory` publica `service.py` (`unidades_asignables`, `unidad_es_asignable`, `marcar_unidad_prestada`, `liberar_unidad`) y rechaza `prestado` por la API. **Pendiente en `loans`:** usar esas funciones y no asignar unidades en `mantenimiento`/`baja`; sigue habiendo dos fuentes (`PRESTADO` en `inventory` frente a `ENTREGADO` en `loans`) hasta que lo adopte | `inventory/service.py`, `loans/` | Perfil 3 |
| DT-26 | Baja | `NAMING_CONVENTION` vuelve a prefijar los nombres de `CheckConstraint` pasados a `create_table` o `op.create_check_constraint`: las bases creadas con Alembic tienen `ck_<tabla>_ck_<tabla>_<x>` y las creadas con `create_all` (tests) `ck_<tabla>_<x>`. Afecta a `0006` y a cualquier migración con `CHECK`. `0010` lo evita con SQL directo y tolera ambos nombres | `alembic/versions/0006_inventory_init.py`, `app/database.py` | Perfil 1 |
| DT-21 | Media | El `.gitignore` de `origin/main` (backend) no tiene `.coverage` ni `htmlcov/` (sí están en `develop` y `staging`). Se resuelve con el próximo merge `develop` → `main` | `Backend-PrestaMeDios/.gitignore` | Perfil 1 |
| DT-09 | Baja | `spaces` usa `str, Enum` y estados como `String(20)`, distinto del patrón `StrEnum` \+ `SAEnum` de `inventory` | `spaces/` | `spaces` |
| ~~DT-12 (parcial)~~ | Baja | El rol `icse` fue **eliminado** del frontend (SPEC-02 §6). Queda renombrar `figma-make-app` en `package.json` | `package.json` | Frontend |
| DT-15 | Baja | `app/database.py` lee `DATABASE_URL` por su cuenta y `app/core/settings.py` también (duplicación tolerada para no tocar el engine compartido) | `app/database.py` | Perfil 1 |

---

## 5\. Coordinación pendiente entre perfiles

> Sólo los pedidos abiertos, en curso o informativos vigentes, en una línea. El texto completo de cada uno, y los cerrados, en `docs/coordinacion.md`; casi todos tienen además su detalle en el spec que se cita.

| Fecha | De → Para | Pedido | Estado |
| :---- | :---- | :---- | :---- |
| 2026-12-28 | P1 → P2 | **SPEC-04 v1.4.0 (`APROBADO`):** programar la cantidad de lockers configurable por sede, pedida por la referente (tareas D-07…D-10), con los PR abiertos de `config` ya en `develop` | Abierto |
| 2026-12-22 | P1 → P3 | **SPEC-15 CD-01:** versión nueva de SPEC-05 para rechazar retiros y devoluciones en días no hábiles (`422 DIA_NO_HABIL`), al pedir, aprobar y ajustar. Las funciones de `config` están en backend PR \#66, sin mergear | Abierto |
| 2026-12-22 | P1 → P4 | **SPEC-15 CD-02:** evaluar si la disponibilidad de `spaces` usa el mismo calendario. No bloquea | Abierto |
| 2026-12-15 | P1 → P3 | **SPEC-14 CH-01, CH-02, CH-04:** función `movimientos` de `loans` para la auditoría; cancelar una orden aprobada sin retirar y vista de equipos retirados, sólo si lo confirma la referente | Abierto |
| 2026-12-15 | P1 → P4 | **SPEC-14 CH-05, CH-06** (CH-03 cerrado): función `movimientos` de `spaces`; historial de transiciones de las reservas con actor | Abierto |
| 2026-12-15 | P1 → todos | **SPEC-14 CH-07:** la pantalla "Historial de Solicitudes" pasa a llamarse "Auditoría" | Informativo |
| 2026-12-08 | P5 → P1 | **C-N08**, **C-N10:** `emails_por_ids(db, ids)` en `users/service.py` para `enviar-correos` (SPEC-06 §6.4.5); sin ella el comando sale con código 2. Los tipos de SPEC-13 ya están en `notifications` | En revisión (backend PR \#61) |
| 2026-12-08 | P5 → P3 | **C-N09:** `lineas_entregadas_hasta(db, hasta)` en `loans/service.py` para `avisar-vencimientos` (SPEC-06 §6.4.5, D-N12) | Abierto |
| 2026-12-05 | P5 → P3, P4 | `crear_notificacion` ya está en `develop`: llamarla desde `loans` (C-N01) y `spaces` (C-N02), dentro de la transacción (SPEC-06 §6.3) | Abierto |
| 2026-12-01 | P1 → P3 | **CS-03**, **CS-04** (SPEC-13 v1.2.0, responde C20): llamar a `registrar_llamado_de_atencion` por demora y por no retiro (confirmado por la referente), para estudiantes y docentes, uno por orden y causa; semáforo en el panel docente (PRE-20). No bloquean | Abierto |
| 2026-11-24 | P3 → P1 | **Aval U2** de SPEC-10 a `loans`, con tres observaciones; la (3): reemplazar el `REGLAMENTO_USO` provisorio por el Reglamento antes de las pruebas en el Laboratorio | Dado; observaciones pendientes |
| 2026-11-23 | P2 → P3 | Q1 cerrada (D-18); `reservas_afectadas` y `ordenes_afectadas`; avisar antes de cambiar las firmas de `historial_de_unidad` o `reservas_futuras_de_unidad` | Informativo |
| 2026-11-22 | P1 → P5 | **X2** (SPEC-11): `enviar-correos` respeta `EMAIL_LIMITE_DIARIO` (deja pendientes, no fallidos), prioriza los individuales y va a `deploy/crontab` con latido | Abierto |
| 2026-11-22 | P1 → P3 | **X1** (SPEC-11): `procesar-vencimientos` a `deploy/crontab` con latido y frecuencia en SPEC-05 | Abierto |
| 2026-11-22 | P1 → todos | **X3…X5** (SPEC-11): CI en rojo no se mergea y las migraciones necesitan `downgrade`; variables nuevas en `.env.example` y `deploy/.env.prod.example`; producción sólo con tags de `main` | Vigente |
| 2026-11-12 y 2026-11-11 | P1 → P3, P4, P5 | **H1…H3** (SPEC-09): adoptar el horario por sede con `datos_de_sede` o `GET /api/v1/config/sedes` (dos filas en `docs/coordinacion.md`) | Abierto H1 (`spaces`) y H3 (portal); H2 hecho |
| 2026-11-11 | P3 → P1 | Días de atención y calendario de cierres por sede en `config`, para `loans` | Respondido por SPEC-15, implementado (backend PR \#66); falta que entre a `develop` |
| 2026-11-07 | P3 → P2 | Funciones de la Fase 2 de SPEC-05 publicadas; falta cerrar Q1 en el plan de SPEC-05 | Abierto (P3) |
| 2026-11-07 | P5 → P4 | **C-N02:** eventos de reservas y `crear_notificaciones` al rechazar superpuestas (RES-05) | Abierto |
| 2026-11-02 | P1 → P4 | Entrevista del 16/10: solicitante en el calendario (admins), aviso de anticipación con el correo de la sede, motivo del día bloqueado, revertir bloqueos, horario por sede | Abierto |
| 2026-11-02 | P1 → P4 | Lectura de reservas por usuario en `spaces/service.py`, para USR-06 y USR-07 | Abierto |
| 2026-11-02 | P1 → P3 | Respuestas a SPEC-05 §16; quedan C1, C3, C5 y C13 | Abierto |
| 2026-10-23 | P2 → P1 | (b) evaluar si se parametriza el tope 15 del `CHECK` de `max_dias_prestamo` | Abierto (b) |
| 2026-10-23 | P2 → P5 | El asistente consulta stock con `GET /api/v1/inventory/equipamiento`, sin endpoints para IA | Informativo |
| 2026-10-23 | P1 → P2, P3 | Interfaz de estado y disponibilidad de unidades en el spec de `loans` (DT-20) | Abierto |
| 2026-10-23 | P1 → P3, P4 | Funciones de lectura de solicitudes por usuario para USR-06…08 | Abierto |

---

## 6\. Preguntas abiertas para la referente (Natalia Ader)

1. ¿La anticipación mínima de 24 h aplica también a los **docentes**? (ADR-011 asume que sí; la entrevista del 16/10 sólo lo confirmó para estudiantes, en préstamos y reservas de espacios)
2. Sanciones (SPEC-13 §11.1). Mientras tanto rigen los valores por defecto, entre paréntesis:
   - ¿"1 mes" de suspensión son 30 días o un mes calendario? (30 días; Q-03)
   - ¿Un docente puede ver el semáforo de otro docente? (no, sólo el de los estudiantes de su sede; Q-11)
   - ¿Los llamados pendientes también se reinician con el año? (no; Q-09)
   - ¿Quién registra una rotura o pérdida? (el administrador de la sede o el Superadministrador; Q-10)
   - ¿El contador de llamados vuelve a cero al convertirse en falta? (sí; Q-01) ¿Las faltas que causaron una suspensión automática dejan de contar? (sí; Q-04)
3. Horario y correo (SPEC-09 §10.1): ¿desde cuándo rigen los horarios informados? ¿Dónde se muestra el correo general del laboratorio?
4. Días no hábiles (SPEC-15 Q-01): ¿los asuetos y licencias valen siempre para las dos sedes? (por defecto, se elige la sede en cada carga)
5. Panel, historial y anotaciones (SPEC-14 §11.1). Entre paréntesis, lo que rige mientras tanto:
   - ¿"Cancelar solicitudes en curso" incluye una orden aprobada que todavía no se retiró? (sólo pendientes; Q-01)
   - ¿"Equipos utilizados" es la lista de órdenes o cada equipo retirado? (la lista de órdenes; Q-02)
   - Si un administrador se va, ¿sus notas personales pasan a alguien? (no, quedan inaccesibles; Q-03)

> Respondidas en diciembre de 2026 (Docs PR \#73): las faltas se reinician con el año calendario; la suspensión dura 1 mes; las sanciones valen para estudiantes y docentes; la demora y el no retiro son llamado de atención; romper o perder un equipo es falta directa; la delegación dura hasta 90 días (SPEC-13). Ushuaia atiende de 9 a 16 y Río Grande de 10 a 17; hay un correo por sede y uno general; el Administrador Local edita el horario de su sede (SPEC-09). Sólo se retira y se devuelve en días hábiles (SPEC-15).

> Resueltas el 2026-11-02 (entrevista del 16/10 y definiciones del equipo, ADR-022): no hay estudiantes sin DNI argentino (D-03 confirmada); el usuario suspendido no inicia sesión y ve "Tu cuenta está suspendida" (D-08 confirmada); la anticipación de 24 h aplica a las reservas de espacios de estudiantes.

> Resueltas internamente el 2026-10-07: dominio de email (D-02 → sin restricción) e interpretación de las 24 h (D-07 → anticipación mínima).

---

## 7\. Bitácora

La bitácora completa está en `docs/bitacora.md` §1. Cada tarea relevante agrega allá una fila **arriba** (fecha, perfil, evento) y actualiza la línea "Última actualización" de este archivo. Últimos eventos:

- 2026-12-24 · P1 · SPEC-14 Fase B verificada; los PR abiertos del Perfil 1, probados juntos; recuento del ERS (35 de 47); DT-25 y DT-29 cerradas.
- 2026-12-24 · P1 · SPEC-15 v1.0.1 implementada, en PR borradores (backend PR \#66, frontend PR \#49).
- 2026-12-24 · P1 · SPEC-14 Fase C implementada, en PR borradores (backend PR \#65, frontend PR \#48); plan y tareas de SPEC-15 en `BORRADOR`; H1 de SPEC-12 cerrado.
- 2026-12-22 · P1 · SPEC-09 v1.1.0 implementada, en PR borradores (backend PR \#63, frontend PR \#46).
- 2026-12-22 · P1 · SPEC-14 v1.0.0 en `main` (Docs PR \#70), con ADR-032 y sus pedidos.
- 2026-12-22 · P1 · Respuestas de la referente: SPEC-13 v1.1.1, SPEC-09 v1.1.0 y SPEC-15 v1.0.0 aprobados (Docs PR \#73).
- 2026-12-15 · P1 · H2 de SPEC-12 cerrado: el paso de la caché va en `docs/operacion.md` §5.2 y §9.3.
- 2026-12-15 · P1 · Revisión de los pedidos de §5 contra `develop`: 15 cerrados en `docs/coordinacion.md` §2.
- 2026-12-15 · P1 · Reorganización de `MEMORY.md` en `docs/decisiones.md`, `docs/coordinacion.md` y `docs/bitacora.md`.
- 2026-12-15 · P1 · SPEC-13 v1.0.2 (límites del delegado sobre cuentas `SUPERADMIN`) y SPEC-12 v1.0.4 (editorial).
- 2026-12-15 · P1 · SPEC-13 implementado en PR borradores (backend PR \#58 y \#59, frontend PR \#43 y \#44).
- 2026-12-11 · P1 · SPEC-12 v1.0.3, tras la revisión de la Fase B.
- 2026-12-08 · P5 · SPEC-06 Fase C aprobada (v1.2.0) e implementada.
- 2026-12-05 · P5 · SPEC-06 Fase B cerrada.
