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

> **Última actualización:** 2026-12-15 · Perfil 1 (reorganización de `MEMORY.md`: ADR, coordinación y bitácora pasan a `docs/`, sin cambios de texto; el historial de esta línea quedó en `docs/bitacora.md` §4). Antes, ese mismo día · Perfil 1 (SPEC-13 implementado en PR borradores apilados sobre SPEC-12 Fase B).

---

## 1\. Estado actual (al 2026-12-15)

| Ítem | Valor |
| :---- | :---- |
| Próximo hito | Mesa de febrero de 2027: funcionalidad completa el 29/01, congelamiento de código el 07/02, cierre firme el 24/02 (`docs/planificacion-mesa-febrero.md`). El cronograma vive en ClickUp |
| Cobertura del ERS | Última estimación, del 2026-11-10: 32 de 47 requisitos (22 desde la pantalla y 10 sólo con backend), en `docs/presentaciones/analisis-estado-y-produccion.md` §4.1. Está desactualizada. La cátedra pide al menos 80 %; la planificación apunta a 90 % |
| Metodología | Scrum (ClickUp) \+ Spec-Driven Development |
| Perfiles | Cinco, según `AGENTS.md` §3 y `docs/perfiles.md` (ADR-017, ADR-018) |
| Constitución | v1.1.0 vigente, **sin ratificación del equipo registrada**. Enmienda 1.1.1 propuesta (ADR-019, ADR-021) |
| Entorno local | Python ≥ 3.11 (validado con 3.12 y 3.14) · PostgreSQL con `btree_gist` (validado con 16 y 18) · base de tests `prestamedios_test` |
| Último conteo de tests | Backend: 963 en `develop` con SPEC-06 Fase C (2026-12-08) y 1054 en la rama de SPEC-13 Fase B (backend PR \#59, 2026-12-15). Frontend: 268 (2026-12-08) |
| Numeración | `spec-07` reservado para `assistant` (Perfil 5, IA-01…IA-03). La migración `0025` es de SPEC-06 Fase C y la `0026` de SPEC-13 Fase B |

### Specs

| Spec | Módulo · Perfil | Estado | Qué falta |
| :---- | :---- | :---- | :---- |
| SPEC-13 | `users`, `config`, `core` · P1 | `APROBADO` v1.0.1 (ADR-030). Implementado en PR borradores apilados sobre SPEC-12 Fase B: Fase A, sanciones (USR-09, migración `0024`, backend PR \#58, frontend PR \#43); Fase B, delegación (GLO-01, migración `0026`, backend PR \#59, frontend PR \#44) | CI cuando los PR apunten a `develop`; revisión y merge; respuestas de la referente (Q-01…Q-06) |
| SPEC-12 | sesión por pestaña · P1 | `APROBADO` v1.0.3 (ADR-028). Fase A (API sin caché) en `develop` (backend PR \#51, frontend PR \#35). Fase B (cierre de sesión en el servidor, migración `0023`) en revisión (backend PR \#57, frontend PR \#42) | Recorridos manuales de AC-135 y AC-136; merge de la Fase B |
| SPEC-11 | despliegue y CI · P1 | `APROBADO` v1.0.0 (ADR-027). Bloques A a D en `develop` (backend PR \#41, \#42 y \#45; frontend PR \#30 y \#31) | Pruebas de `deploy/` con cuentas reales (CD-02…CD-06), instalación en el Laboratorio (bloque E), propuesta de D-05, P-01…P-05 |
| SPEC-10 | consistencia visual · P1 | `EN REVISIÓN` v0.25.3. Entregas 1 y 2 aprobadas y mergeadas (frontend PR \#28, \#36 y \#34) | Cierre del spec |
| SPEC-09 | `config`, `users` · P1 | `IMPLEMENTADO` v1.0.1 (2026-11-18) | H1 (`spaces`) y H3 (portal) para cerrar DT-33; H2 (`loans`) hecho |
| SPEC-08 | `spaces` · P4 | `APROBADO` v1.1.0 (retrospectivo; K1, RES-02 y GLO-04). Implementado con auth y alcance de sede | H1 de SPEC-09, notificaciones (C-N02), K1, conciliar `tasks.md` con el código, Fases 2, 4 y 5 en `BORRADOR` |
| SPEC-06 | `notifications` · P5 | `APROBADO` v1.2.0. Fases A y B `IMPLEMENTADAS` en `develop` (comunicados y portal; campanita y `crear_notificacion`, backend PR \#54, frontend PR \#38). Fase C (correo y alertas, NOV-03, ADR-031, migración `0025`) aprobada e implementada el 2026-12-08 | C-N08 (P1) y C-N09 (P3) para que la Fase C envíe y avise; H3 de SPEC-09; que `loans` y `spaces` llamen a `crear_notificacion` (C-N01, C-N02) |
| SPEC-05 | `loans` · P3 | `APROBADO` v1.0.3. Fases 1 y 2 (solicitar y validar, con aval de alta gama) en `develop`, backend y frontend; horario por sede (T1.13, backend PR \#47, frontend PR \#39). Fase 3 (mostrador): backend en `develop` (PR \#49, migración `0022`) | Pantalla "Gestión de Entregas"; notificaciones (T2.13, T3.10); renovación (T1.14); Fases 4 y 5 sin plan (PRE-08, PRE-11, PRE-16, PRE-20) |
| SPEC-04 | `inventory` · P2 | `IMPLEMENTADO` v1.3.2 (2026-12-01). Fases A, B y C en `develop` (backend PR \#14, \#24 y \#50; frontend PR \#9, \#13 y \#34). Trazabilidad en §13 | Inventario real por sede, datos de demo y manual de uso |
| SPEC-03 | `users`, `core`, `files` · P1 | `IMPLEMENTADO` v1.1.0 (2026-11-10) | — (K1 y K6 son de otros perfiles, §5) |
| SPEC-02 | integración de seguridad · P1 | `IMPLEMENTADO` v1.0.1 (2026-10-08) | — |
| SPEC-01 | `core`, `users`, `config` · P1 | `IMPLEMENTADO` v1.0.0 (2026-10-07) | — |

**Requisitos sin spec:** Perfil 1, USR-06…08 y GLO-05 · Perfil 3, PRE-08, PRE-11, PRE-16 y PRE-20 (Fases 4 y 5 de SPEC-05) · Perfil 5, IA-01…IA-03 (SPEC-07, `assistant` no iniciado).

El snapshot detallado por módulo y rama del 2026-11-10 está en `docs/bitacora.md` §3.

---

## 2\. Decisiones de arquitectura (ADR) — índice

> Texto completo, motivo y estado detallado en `docs/decisiones.md`. Una decisión nueva va **arriba** allá y aquí, con el mismo ID.

| ID | Fecha | Decisión | Estado |
| :---- | :---- | :---- | :---- |
| ADR-031 | 2026-12-08 | SPEC-06 Fase C: correo de los avisos y alertas de vencimiento desde `notifications`, con funciones públicas de `users` (C-N08) y `loans` (C-N09) | Vigente; faltan C-N08 y C-N09 |
| ADR-030 | 2026-12-01 | SPEC-13: sanciones (USR-09) y delegación temporal materializada del Superadministrador (GLO-01) | Vigente |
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
- **Horario operativo:** 09:00–16:00 (supervisión presencial obligatoria).  
- **Anticipación mínima:** toda solicitud de préstamo o reserva se envía con al menos 24 h de antelación (configurable, ADR-011).  
- **Registro:** cualquier email válido; la cuenta queda "Pendiente en aprobación" hasta que un administrador con jurisdicción la valida. Un rechazo conserva la cuenta (ADR-010).  
- **Lockers:** numerados 1–7 por sede.  
- **Horario por sede (2026-10-16):** cada sede tiene su propio horario de atención (p. ej. Ushuaia 09:00–16:00, Río Grande 10:00–17:00). Desde SPEC-09, `config` guarda una clave por sede (`horario.<sede>.*`, ADR-025); las globales `horario.apertura`/`horario.cierre` quedan obsoletas hasta cerrar DT-33.
- **Sanciones (ADR-022):** llamado de atención (faltas leves: retrasos, equipos devueltos helados) → al 3.º, una falta → con 1 falta el admin evalúa, con 2 suspensión automática por tiempo fijo, que el admin puede levantar antes. Cada llamado o sanción se avisa por email.
- **Renovación de notebooks:** presencial (se revisa el equipo en el mostrador) y mediante una nueva solicitud en la app, para dar oportunidad a otros solicitantes.
- **Delegación de Superadministrador:** temporal, sólo a un Admin Local, con duración fijada al delegar y revocable antes.
- **Alta gama:** la piden estudiantes y docentes (estos con regularidad); el aval es el PDF de la resolución del Consejo (CICSE/ICSE).
- **Requisito futuro:** Isla de Digitalización de Archivos Físicos (VHS, S-VHS, Beta, Hi8).

---

## 4\. Deuda técnica abierta

> La deuda resuelta está en `docs/bitacora.md` §2. Al resolver una, se mueve allá con la fecha y el PR.

| ID | Severidad | Descripción | Ubicación | Responsable sugerido |
| :---- | :---- | :---- | :---- | :---- |
| DT-33 | Baja | **Claves globales de horario obsoletas** (SPEC-09 RN-81). Después de `0017_config_sedes`, `horario.apertura` y `horario.cierre` quedan no editables pero se siguen leyendo hasta que `spaces` y el portal adopten `datos_de_sede` o `GET /config/sedes` (H1, H3; `loans` ya no las lee desde el backend PR \#47, H2). Se borran con una migración del Perfil 1 cuando `grep` sobre `develop` no encuentre lectores | `config/seed.py`, `spaces/service.py`, `Frontend-PrestaMeDios/src/features/notifications/services/notificationsApi.ts` | Perfil 1 (tras H1 y H3) |
| DT-34 | Baja | **`usuarios.telefono` admite nulos** (SPEC-09 RN-87, D-16 de SPEC-03). Desde la Fase B toda cuenta nueva tiene teléfono, pero las cargadas antes pueden no tenerlo. Pasar la columna a `NOT NULL` cuando no queden nulos | `users/models.py` | Perfil 1 |
| DT-29 | Media | La tercera entrevista (16/10/2026) quedó registrada en el ERS (bibliografía e Iteración 5), pero los textos de USR-05, USR-09, GLO-01, GLO-03, GLO-04, RES-03, PRE-05 y PRE-11 y sus casos de uso todavía no reflejan ADR-022. **2026-11-10 (Perfil 1, K7 de SPEC-03):** requisitos y casos de uso actualizados en la rama `docs/ers-adr-022`, junto con GLO-02, los CU de reserva y aprobación de espacios y el CU de USR-02 (respuesta neutra, D-06 de SPEC-03). Se cierra al mergear ese PR | `docs/ERS.md` | Perfil 1 (PR al ERS) |
| DT-19 | Baja | Tres estilos de valores de enum: `core` en MAYÚSCULAS (`ACTIVO`), `inventory`/`loans` en minúsculas (`disponible`, `pendiente`), `spaces` capitalizados (`Pendiente`). Requiere decisión del equipo antes de unificar | Varios módulos | Equipo |
| DT-20 | Alta | **Parcial (2026-10-23, SPEC-04):** `inventory` publica `service.py` (`unidades_asignables`, `unidad_es_asignable`, `marcar_unidad_prestada`, `liberar_unidad`) y rechaza `prestado` por la API. **Pendiente en `loans`:** usar esas funciones y no asignar unidades en `mantenimiento`/`baja`; sigue habiendo dos fuentes (`PRESTADO` en `inventory` frente a `ENTREGADO` en `loans`) hasta que lo adopte | `inventory/service.py`, `loans/` | Perfil 3 |
| DT-26 | Baja | `NAMING_CONVENTION` vuelve a prefijar los nombres de `CheckConstraint` pasados a `create_table` o `op.create_check_constraint`: las bases creadas con Alembic tienen `ck_<tabla>_ck_<tabla>_<x>` y las creadas con `create_all` (tests) `ck_<tabla>_<x>`. Afecta a `0006` y a cualquier migración con `CHECK`. `0010` lo evita con SQL directo y tolera ambos nombres | `alembic/versions/0006_inventory_init.py`, `app/database.py` | Perfil 1 |
| DT-21 | Media | El `.gitignore` de `origin/main` (backend) no tiene `.coverage` ni `htmlcov/` (sí están en `develop` y `staging`). Se resuelve con el próximo merge `develop` → `main` | `Backend-PrestaMeDios/.gitignore` | Perfil 1 |
| DT-25 | Baja | IA-02 del ERS decía "acceso de lectura a la base de datos", contra la Arquitectura del propio ERS y la Constitución P2.3. **2026-11-02:** corregido en `docs/ERS.md` (IA-02 y paso 3 del CU del asistente: lectura mediante la API REST con la sesión del usuario); se cierra al mergear el PR con revisión del Perfil 5 | `docs/ERS.md` | Perfil 1 (PR al ERS) |
| DT-09 | Baja | `spaces` usa `str, Enum` y estados como `String(20)`, distinto del patrón `StrEnum` \+ `SAEnum` de `inventory` | `spaces/` | `spaces` |
| ~~DT-12 (parcial)~~ | Baja | El rol `icse` fue **eliminado** del frontend (SPEC-02 §6). Queda renombrar `figma-make-app` en `package.json` | `package.json` | Frontend |
| DT-15 | Baja | `app/database.py` lee `DATABASE_URL` por su cuenta y `app/core/settings.py` también (duplicación tolerada para no tocar el engine compartido) | `app/database.py` | Perfil 1 |

---

## 5\. Coordinación pendiente entre perfiles

> Sólo los pedidos abiertos, en curso o informativos vigentes, en una línea. El texto completo de cada uno, y los cerrados, en `docs/coordinacion.md`; casi todos tienen además su detalle en el spec que se cita. ⚠ marca filas que parecen resueltas por lo que dicen otras filas o los specs: confirmarlo con quien las abrió antes de cerrarlas.

| Fecha | De → Para | Pedido | Estado |
| :---- | :---- | :---- | :---- |
| 2026-12-08 | P5 → P1 | **C-N08**, **C-N10:** `emails_por_ids(db, ids)` en `users/service.py` para `enviar-correos` (SPEC-06 §6.4.5); sin ella el comando sale con código 2. Los tipos de SPEC-13 ya están en `notifications` | Abierto |
| 2026-12-08 | P5 → P3 | **C-N09:** `lineas_entregadas_hasta(db, hasta)` en `loans/service.py` para `avisar-vencimientos` (SPEC-06 §6.4.5, D-N12) | Abierto |
| 2026-12-05 | P5 → P3, P4 | `crear_notificacion` ya está en `develop`: llamarla desde `loans` (C-N01) y `spaces` (C-N02), dentro de la transacción (SPEC-06 §6.3) | Abierto |
| 2026-12-01 | P1 → P5 | **CS-01**, **CS-02** (SPEC-13): tipos de sanción y delegación en `notifications` y Fase C de SPEC-06 | Abierto ⚠ C-N10 y la Fase C de SPEC-06 (2026-12-08) parecen cubrirlo |
| 2026-12-01 | P1 → P3 | **CS-03**, **CS-04** (SPEC-13, responde C20): llamar a `registrar_llamado_de_atencion` en la devolución demorada; semáforo en el panel docente (PRE-20). No bloquean | Abierto |
| 2026-11-25 | P2 → P3 | El `SUPERADMIN` no puede aprobar: `obtenerReglas` no manda `?sede=` (`AprobarOrdenModal.tsx`) | En curso ⚠ el frontend de T1.13 ya está en `develop` (PR \#39) |
| 2026-11-24 | P1 → todos | **SPEC-12 H2:** en demos, no duplicar pestañas hasta que la Fase A esté en `develop`; vaciar la caché del navegador del Laboratorio después del despliegue | Abierto ⚠ la Fase A ya está en `develop`; queda lo de la caché |
| 2026-11-24 | P1 → P1 | **SPEC-12 H1:** el `nginx.conf` de producción no cachea `/api/` y respeta el `no-store` | Abierto |
| 2026-11-24 | P3 → P1 | **Aval U2** de SPEC-10 a `loans`, con tres observaciones; la (3): reemplazar el `REGLAMENTO_USO` provisorio por el Reglamento antes de las pruebas en el Laboratorio | Dado; observaciones pendientes |
| 2026-11-23 | P2 → P3 | Q1 cerrada (D-18); `reservas_afectadas` y `ordenes_afectadas`; avisar antes de cambiar las firmas de `historial_de_unidad` o `reservas_futuras_de_unidad` | Informativo |
| 2026-11-22 | P1 → P5 | **X2** (SPEC-11): `enviar-correos` respeta `EMAIL_LIMITE_DIARIO` (deja pendientes, no fallidos), prioriza los individuales y va a `deploy/crontab` con latido | Abierto |
| 2026-11-22 | P1 → P3 | **X1** (SPEC-11): `procesar-vencimientos` a `deploy/crontab` con latido y frecuencia en SPEC-05 | Abierto |
| 2026-11-22 | P1 → todos | **X3…X5** (SPEC-11): CI en rojo no se mergea y las migraciones necesitan `downgrade`; variables nuevas en `.env.example` y `deploy/.env.prod.example`; producción sólo con tags de `main` | Vigente |
| 2026-11-18 | P1 → P5 | Cuarta entrevista (ADR-026): las notificaciones y los avisos de sanciones todavía no salen por correo | Abierto ⚠ la Fase C de SPEC-06 lo implementa |
| 2026-11-12 y 2026-11-11 | P1 → P3, P4, P5 | **H1…H3** (SPEC-09): adoptar el horario por sede con `datos_de_sede` o `GET /api/v1/config/sedes` (dos filas en `docs/coordinacion.md`) | Abierto H1 (`spaces`) y H3 (portal); H2 hecho |
| 2026-11-11 | P3 → P1 | Días de atención y calendario de cierres por sede en `config`, para `loans` (depende de la pregunta 4 de §6) | Abierto |
| 2026-11-10 | P1 → P3, P4, P5 | SPEC-03 §13: K1 (`solicitante` en `ReservaEspacioResponse`, P4), K3 (P3) y K6 (P5) | Abierto ⚠ K3 se atendió el 2026-11-11 (backend PR \#34) |
| 2026-11-08 | P1 → P5 | **K6**, RN-77: cómo mandar cada aviso con `enviar_correo(TipoCorreo.NOTIFICACION, …)` después del commit | Abierto ⚠ la Fase C de SPEC-06 lo implementa |
| 2026-11-08 | P1 → P3, P4, P5 | SPEC-03 v1.1.0 §13: K1, K2, K3, K6, K10 y K11 | Abierto ⚠ K2, K3 y K10 parecen resueltos |
| 2026-11-07 | P3 → P2 | Funciones de la Fase 2 de SPEC-05 publicadas; falta cerrar Q1 en el plan de SPEC-05 | Abierto (P3) |
| 2026-11-07 | P5 → P3 | **C-N01:** llamar a `crear_notificacion` en los eventos de SPEC-05 §10.3. **C-N07:** aviso de vencimiento desde `loans` | Abierto ⚠ C-N07 lo reemplaza D-N12 (C-N09) |
| 2026-11-07 | P5 → P4 | **C-N02:** eventos de reservas y `crear_notificaciones` al rechazar superpuestas (RES-05) | Abierto |
| 2026-11-07 | P5 → P1 | **C-N03…C-N05:** programar `enviar-correos`; avisar si cambian las claves de horario; fila del Perfil 5 en `AGENTS.md` y `docs/perfiles.md` | Abierto ⚠ la fila del Perfil 5 se actualizó el 2026-12-01 |
| 2026-11-07 | P5 → Equipo | **C-N06:** `Navbar.tsx` cambia sólo para montar `NotificationBell` | Informativo ⚠ la campanita ya está en `develop` |
| 2026-11-07 | P2 → P1, P3 | SPEC-04 v1.2.0 responde los pedidos de SPEC-05 §16 (C11, C14, C16, C17, C18; D-07 retirado) | Abierto ⚠ SPEC-04 está `IMPLEMENTADO` |
| 2026-11-06 | P3 → P1 | SPEC-05 v0.3.0 pide C19 (horario por sede, numeración) y C20 (sanciones); C3 y C5 quedan para el equipo | Abierto ⚠ SPEC-05 aprobado; C19 lo respondió SPEC-09 y C20, SPEC-13 |
| 2026-11-06 | P2 → P3 | C8 atendido; quedaban sin responder C11, C14, C17 y C18 | Abierto ⚠ los respondió SPEC-04 v1.2.0 |
| 2026-11-02 | P1 → P4 | Entrevista del 16/10: solicitante en el calendario (admins), aviso de anticipación con el correo de la sede, motivo del día bloqueado, revertir bloqueos, horario por sede | Abierto |
| 2026-11-02 | P1 → P4 | Lectura de reservas por usuario en `spaces/service.py`, para USR-06 y USR-07 | Abierto |
| 2026-11-02 | P1 → P3 | Respuestas a SPEC-05 §16; quedan C1, C3, C5 y C13 | Abierto |
| 2026-10-23 | P2 → P1 | (b) evaluar si se parametriza el tope 15 del `CHECK` de `max_dias_prestamo` | Abierto (b) |
| 2026-10-23 | P2 → P5 | El asistente consulta stock con `GET /api/v1/inventory/equipamiento`, sin endpoints para IA | Informativo |
| 2026-10-23 | P1 → P2…P5 | Compartir Constitución, `AGENTS.md`, `MEMORY.md` y `docs/perfiles.md`; trabajar con spec aprobado | Abierto ⚠ |
| 2026-10-23 | P1 → P3 | Spec de `loans` que resuelva DT-16…DT-18 | Abierto ⚠ SPEC-05 aprobado y DT-16…DT-18 resueltas |
| 2026-10-23 | P1 → P2, P3 | Interfaz de estado y disponibilidad de unidades en el spec de `loans` (DT-20) | Abierto |
| 2026-10-23 | P1 → P3, P4 | Funciones de lectura de solicitudes por usuario para USR-06…08 | Abierto |
| 2026-10-07 | P1 → `loans` | Validar anticipación mínima y plazos `prestamo.*.max_dias` | Abierto ⚠ probablemente cubierto por la Fase 1 de SPEC-05 |

---

## 6\. Preguntas abiertas para la referente (Natalia Ader)

1. ¿La anticipación mínima de 24 h aplica también a los **docentes**? (ADR-011 asume que sí; la entrevista del 16/10 sólo lo confirmó para estudiantes, en préstamos y reservas de espacios)
2. Sanciones (ADR-022): ¿el contador de llamados de atención vuelve a cero al convertirse en falta (cada 3 llamados, 1 falta)? ¿Las faltas vencen (por ejemplo, por cuatrimestre)? ¿Cuántos días dura la suspensión por defecto?

3. Horario y correo de cada laboratorio (SPEC-09 §10.1, H4): ¿cuál es el horario real de cada sede? (respuesta parcial del 2026-11-11: Ushuaia lo va a extender y Río Grande lo mantiene; faltan las horas y desde cuándo) ¿Qué correo de contacto se muestra en cada sede cuando una solicitud no cumple la anticipación mínima? ¿Hay días en que algún laboratorio no abre? ¿Los Administradores Locales tienen que poder cambiar el horario de su sede?
4. Préstamos de equipos y días de cierre (pregunta 1 de SPEC-05 §15.2; complementa la 3): ¿se pueden retirar o devolver equipos los **sábados, domingos y feriados**? ¿Cómo se informan los feriados y los cierres puntuales (paros, mantenimiento) para que el sistema no los ofrezca? Hoy el formulario de préstamos sólo avisa si se elige un fin de semana, y el administrador puede aprobar o ajustar el horario a un día cerrado

> Resueltas el 2026-11-02 (entrevista del 16/10 y definiciones del equipo, ADR-022): no hay estudiantes sin DNI argentino (D-03 confirmada); el usuario suspendido no inicia sesión y ve "Tu cuenta está suspendida" (D-08 confirmada); la anticipación de 24 h aplica a las reservas de espacios de estudiantes.

> Resueltas internamente el 2026-10-07: dominio de email (D-02 → sin restricción) e interpretación de las 24 h (D-07 → anticipación mínima).

---

## 7\. Bitácora

La bitácora completa está en `docs/bitacora.md` §1. Cada tarea relevante agrega allá una fila **arriba** (fecha, perfil, evento) y actualiza la línea "Última actualización" de este archivo. Últimos eventos:

- 2026-12-15 · P1 · Reorganización de `MEMORY.md` en `docs/decisiones.md`, `docs/coordinacion.md` y `docs/bitacora.md`.
- 2026-12-15 · P1 · SPEC-13 implementado en PR borradores (backend PR \#58 y \#59, frontend PR \#43 y \#44).
- 2026-12-11 · P1 · SPEC-12 v1.0.3, tras la revisión de la Fase B.
- 2026-12-08 · P5 · SPEC-06 Fase C aprobada (v1.2.0) e implementada.
- 2026-12-05 · P5 · SPEC-06 Fase B cerrada.
