# Perfiles del equipo — Guía de trabajo con agentes de IA

> **Versión:** 1.6.4 · **Fecha:** 2026-12-24 · **Mantiene:** Perfil 1

> **Subordinado a:** `docs/constitution.md` → `AGENTS.md`. Ante cualquier diferencia, prevalecen esos documentos. Este archivo **no** agrega reglas: indica qué le toca a cada perfil y cómo arrancar a trabajar con un agente de IA.

> Estado del código verificado contra `develop` de ambos repositorios y los PR de los tres repositorios al 2026-12-01 (§4 y §5); el del Perfil 1 (§4), al 2026-12-24.

---

## 1\. Cómo usar este documento

1. Buscá tu perfil en la §4 (la asignación de nombres está en ClickUp).  
2. Antes de pedirle algo a tu agente, dale **estos archivos del repo `Docs-PrestaMeDios`** (no alcanza con el repo de back o de front; cómo armar el workspace con los tres repos: `README.md`):  
   - `docs/constitution.md` — principios no negociables.  
   - `AGENTS.md` — reglas operativas, convenciones y requisitos de cada módulo.  
   - `MEMORY.md` — estado actual, decisiones (ADR) y deuda técnica.  
   - Este archivo.  
   - `docs/ERS.md` — requisitos (al menos los de tu perfil).  
3. Pegale el **prompt de arranque** de tu perfil (§4) como primera instrucción.  
4. Trabajá con el flujo SDD de `AGENTS.md` §4: **spec → aprobación → plan → tareas → código → tests**. Sin spec `APROBADO` en `specs/`, el agente no escribe código de aplicación.

---

## 2\. Contexto común

- **Sistema:** PrestaMeDios — préstamos de equipamiento y notebooks, y reservas de espacios (Aula-Estudio, Isla de Edición) del Laboratorio de Medios Audiovisuales (ICSE — UNTDF).  
- **Sedes aisladas:** Ushuaia y Río Grande. Sólo el `SUPERADMIN` opera sobre ambas.  
- **Roles (cuatro, ADR-001):** `SUPERADMIN`, `ADMIN_LOCAL`, `DOCENTE`, `ESTUDIANTE`. Están en `RolUsuario` (`app/core/enums.py`). No existe el rol "Administrador ICSE".  
- **Reglas operativas configurables (GLO-03):** el plazo de préstamo general (4 días), el de notebooks (15 días), el horario (09:00–16:00) y la anticipación mínima (24 h) son **parámetros** que se leen con `obtener_parametro(db, "<clave>")`. No se escriben fijos en el código.  
- **Stack:** FastAPI \+ SQLAlchemy 2.0 async (`asyncpg`) \+ Alembic \+ PostgreSQL (`btree_gist`) · React 19 \+ TypeScript \+ Vite.  
- **Arquitectura:** monolito modular por dominio (`app/modules/<dominio>/`), API-First. Los elementos transversales viven en `app/core/`.

### Lo que ya existe y hay que reutilizar

| Necesidad | Usar | No hacer |
| :---- | :---- | :---- |
| Saber quién llama | `Depends(get_current_user)` de `app/core/deps.py` | Definir un usuario o un enum de roles propio |
| Restringir por rol | `Depends(require_roles(RolUsuario.ADMIN_LOCAL, ...))` | Comparar strings de rol |
| Filtrar por sede | `resolver_alcance_sede(...)`, `sede_para_alta(...)` | Tomar la sede o el `id_usuario` del body |
| Errores de negocio | `AppError(status, "CODIGO", "mensaje")` → `{detail, code}` | `HTTPException` u otro formato de error |
| Sedes | `SedeEnum` de `app/core/enums.py` | Enteros o strings libres |
| Hora del laboratorio | `ahora_lab()`, `ZONA_HORARIA_LAB` de `app/core/settings.py` | `datetime.now()` sin zona |
| Cliente HTTP (front) | `src/lib/api.ts` (token y errores normalizados) | `fetch` directo sin token |
| Sesión y sede (front) | `useAuth()` / `useSede()` de `src/features/auth/AuthContext.tsx` | Selectores de rol o de usuario simulados |
| Nombre y apellido de otros usuarios | `datos_publicos_por_ids(db, ids)` de `app/modules/users/service.py` (SPEC-03) | Importar el modelo `Usuario` para leer datos de terceros |
| Guardar o servir archivos | `vincular_archivo`, `abrir_archivo` y `respuesta_descarga` de `app/modules/files/service.py` (SPEC-03 §6.5) | Guardar archivos por cuenta propia |
| Horario y correo de contacto de una sede | `datos_de_sede(db, sede)` / `datos_de_sedes(db)` de `app/modules/config/service.py`; en el frontend, `obtenerDatosSedes()` de `features/config` (SPEC-09) | Leer `horario.apertura` y `horario.cierre`, que quedan obsoletas (DT-33), o codificar el horario |
| Mandar un correo | `notifications` (SPEC-06), que usa `enviar_correo(TipoCorreo.NOTIFICACION, …)` de `app/core/email.py` | Llamar a SMTP directamente |

### Precisiones sobre reglas que suelen malinterpretarse

- **Solapamientos temporales.** Lo que ya está **adjudicado** (reservas aprobadas o en uso, unidades reservadas o entregadas) se garantiza en PostgreSQL con `EXCLUDE USING gist`. El servicio **puede** consultar antes para devolver un error claro (por ejemplo, `FRANJA_OCUPADA`), pero la garantía final es la restricción de la base, y su violación se traduce a `409`. Las solicitudes **pendientes** concurrentes están permitidas (RES-02), así que no llevan restricción de exclusión. *(Aclaración propuesta en la enmienda 1.1.1 de la Constitución.)*

- **Aislamiento entre dominios.** Un módulo no importa los modelos ni los servicios internos de otro módulo de negocio. Sí se permite:

  - el kernel `app/core/`;  
  - el `Usuario` que devuelve `get_current_user`;  
  - funciones de servicio públicas que el módulo dueño expone explícitamente;  
  - claves foráneas en la base de datos.

  *(Aclaración propuesta en la enmienda 1.1.1.)*

- **"Filtrar por sede en la base de datos"** significa aplicar el filtro en la consulta SQL (`WHERE sede = ...`), no sólo en la interfaz. No se usa Row Level Security.

- **Autenticación:** se hace con dependencias de FastAPI (`Depends`), no con un middleware.

---

## 3\. Mapa de perfiles

| Perfil | Dominio | Backend | Frontend (`src/features/`) | Requisitos |
| :---- | :---- | :---- | :---- | :---- |
| **1 — Core** | Identidad, usuarios, historiales, configuración global, despliegue | `core`, `users`, `config`, `files` | `auth`, `users`, `config`, layout | USR-01…09, GLO-01, GLO-03, GLO-05, GLO-06, despliegue (Docker, CI) |
| **2 — Catálogo y existencias** | Catálogo e inventario físico | `inventory` | `inventory` | PRE-01, PRE-02, PRE-12, PRE-14, PRE-19 |
| **3 — Préstamos y concurrencia** | Órdenes de pedido, aprobación, entrega y devolución | `loans` | `loans` | PRE-03…11, PRE-13, PRE-15…18, PRE-20 |
| **4 — Espacios** | Reserva de Aula-Estudio e Isla de Edición | `spaces` | `spaces` | RES-01…05, GLO-02, GLO-04 |
| **5 — Comunicaciones e IA** | Comunicados, notificaciones, asistente MCP | `notifications`, `assistant` | `notifications`, `assistant` | NOV-01…04, IA-01…03 |

> **Atención con el ERS:** el Módulo 3 del Subsistema 2 ("Operaciones de Pañol y Control de Stock") está **dividido**. PRE-12, PRE-14 y PRE-19 son del Perfil 2; PRE-11, PRE-13 y PRE-15 a PRE-18 son del Perfil 3, porque operan sobre órdenes de préstamo. Del mismo modo, el Subsistema 5 se reparte: GLO-02 y GLO-04 son del Perfil 4, y el resto del Perfil 1\.

---

## 4\. Detalle por perfil

### Perfil 1 — Core: identidad, usuarios y configuración

**Responsabilidades:** autenticación y permisos; usuarios y sus historiales; parámetros globales; kernel `app/core/`; notas privadas de administradores; preferencias de interfaz; despliegue e integración continua.

| Estado | Detalle |
| :---- | :---- |
| Implementado | SPEC-01 y SPEC-02: registro, login JWT, cuatro roles, aislamiento de sede, directorio y aprobación de cuentas, edición de perfil, cambio obligatorio de contraseña, parámetros con historial. SPEC-03: `datos_publicos_por_ids` para otros módulos; recuperación de contraseña por email (USR-02) con el transporte de correo `app/core/email.py`; módulo `files` (foto de perfil USR-03 y PDF de aval PRE-05); renovación deslizante de la sesión con tope de 8 h y "Cerrar todas mis sesiones". SPEC-09: horario y correo de contacto por sede (GLO-03, ADR-022 a y c), con `datos_de_sede` y `GET /config/sedes` (backend PR #35, frontend PR #26), y teléfono obligatorio (USR-05, ADR-022 b; backend PR #38, frontend PR #27). Frontend de login, registro, recuperación de contraseña, perfil con foto, gestión de usuarios y parámetros. Tema claro/oscuro (GLO-06, parcial). SPEC-11: contenedores, CI en cada PR, código de producción (`ENTORNO`, `/health/db`, IP real, límite diario de correos) y `deploy/` (backend PR #41, #42 y #45; frontend PR #30 y #31). SPEC-12 Fase A: API sin caché y sesión del dueño del token (backend PR #51, frontend PR #35) |
| En curso | En PR, apilados en este orden: SPEC-12 Fase B, cierre de sesión en el servidor (migración `0023`, backend PR #57, frontend PR #42) · SPEC-13 v1.2.0, sanciones (USR-09, `0024`, backend PR #58 y #68, frontend PR #43 y #53) y delegación temporal del Superadministrador (GLO-01, `0026`, backend PR #59, frontend PR #44) · sobre la delegación, SPEC-14 Fase A, anotaciones (GLO-05, `0027`, backend PR #60, frontend PR #45) y SPEC-09 v1.1.0, horario editable por el `ADMIN_LOCAL` y correo general (`0029`, backend PR #63, frontend PR #46). Aparte: `emails_por_ids` para SPEC-06 (C-N08, backend PR #61) y tope de sesión de SPEC-03 v1.1.1 (backend PR #62) |
| Pendiente | SPEC-14: mergear la entrada "Mis Solicitudes" del menú del docente (Fase B, USR-06 y USR-07, ya verificada) y la Fase C, auditoría global (USR-08, migración `0028`, backend PR #65, frontend PR #48), apilada sobre la Fase A · SPEC-15, días hábiles y cierres (migración `0030`, backend PR #66, frontend PR #49): mergear, apilada sobre la Fase C de SPEC-14 · borrar las claves globales de horario cuando H1…H3 estén en `develop` (DT-33) y pasar `usuarios.telefono` a `NOT NULL` cuando no queden nulos (DT-34) · SPEC-11: probar `deploy/` con cuentas reales (túnel, R2, Healthchecks.io, tags y una VM; CD-02…CD-06), instalar en la computadora del laboratorio (bloque E, espera P-01…P-04) y proponer que la CI sea obligatoria para mergear (lo que falta de D-05: `main`, `staging` y `develop` ya exigen PR con una aprobación) · SPEC-12: recorrido manual de AC-135 y AC-136 · entrega de `develop` a `staging` y `main` · plan por sprint en `docs/planificacion-mesa-febrero.md` |
| Depende de otros perfiles | USR-06, USR-07 y USR-08 consumen datos de `loans` y `spaces`. Los pedidos están en SPEC-14 §12 (CH-01, CH-02 y CH-04…CH-06) |

**Prompt de arranque:**

```
Trabajo en PrestaMeDios como Perfil 1 (Core: identidad, usuarios, configuración y despliegue).
Leé completos docs/constitution.md, AGENTS.md, MEMORY.md y docs/perfiles.md antes de actuar.
Mis módulos son core, users y config (backend) y auth, users, config y layout (frontend).
No modifiques módulos de otros perfiles: si hace falta un cambio ahí, registralo como
ítem de coordinación en el spec y en MEMORY.md. Seguí el flujo SDD: primero un spec en
specs/ en estado BORRADOR, y no escribas código hasta que yo lo apruebe.
```

---

### Perfil 2 — Catálogo y existencias

**Responsabilidades:** catálogo de equipamiento, unidades físicas, categorías, lockers (1–7 por sede), estados de mantenimiento y vista de stock para administradores.

| Estado | Detalle |
| :---- | :---- |
| Implementado (backend, SPEC-04 Fase A) | Modelos y esquemas de `Categoria`, `Equipamiento` y `UnidadFisica`; alta y listado filtrable por sede, categoría y texto; alta de unidades con sede automática (PRE-19); edición y baja lógica de equipamiento y unidades; matriz de estados en `PATCH /unidades/{id}/estado` (PRE-14; `prestado` sólo lo fija `loans`); vista reducida para estudiantes y docentes; `inventory/service.py` público para `loans`; `CHECK` de locker 1–7 (migración `0010`); autenticación, alcance de sede y plazo por defecto desde `config` |
| Implementado (frontend, SPEC-04 Fase A) | Catálogo conectado a la API (se eliminó el mock); tabla de stock en `admin-stock` con alta, edición, baja lógica y cambio de estado |
| Implementado (SPEC-04 Fases B y C) | Fase B en `develop` (PR \#24; cierre en backend PR \#46 y frontend PR \#33). Fase C (historial por unidad, PRE-12, y `reservas_afectadas`, PRE-14 y PRE-17) en `develop` (backend PR \#50, frontend PR \#34) |
| Pendiente | Datos de demo (Q7 de la planificación) y la pantalla del calendario maestro (PRE-16), si se confirma el reparto D4 de la planificación |
| Límites | Entrega, devolución, renovación y bandeja de órdenes **no** son de este perfil (son del Perfil 3). El estado de la unidad (`disponible`, `prestado`, `mantenimiento`, `baja`) se debe coordinar con `loans` (ver §5) |

**Prompt de arranque:**

```
Trabajo en PrestaMeDios como Perfil 2 (Catálogo y existencias).
Leé completos docs/constitution.md, AGENTS.md, MEMORY.md y docs/perfiles.md antes de actuar.
Mi módulo es inventory (backend y frontend). Requisitos: PRE-01, PRE-02, PRE-12, PRE-14, PRE-19.
Reutilizá get_current_user, require_roles, resolver_alcance_sede, AppError y obtener_parametro
de app/core y config; no definas roles, usuarios ni formatos de error propios.
No modifiques módulos de otros perfiles: si hace falta un cambio ahí, registralo como
ítem de coordinación. Seguí el flujo SDD: primero un spec en specs/ en estado BORRADOR,
y no escribas código hasta que yo lo apruebe.
```

---

### Perfil 3 — Préstamos y concurrencia

**Responsabilidades:** orden de pedido unificada (simple y carrito), validación de plazos (4 días general, 15 notebooks) y anticipación, PDF de aval para alta gama, bandeja administrativa, aprobación con asignación de unidad y ajuste horario, entrega y devolución, renovación de notebooks, cancelación forzada, cancelación automática por no retiro, calendario maestro y panel de observación docente.

| Estado | Detalle |
| :---- | :---- |
| Implementado (backend, en `develop`) | SPEC-05 `APROBADO` (v1.0.0 el 2026-11-07; v1.0.2 el 2026-11-11). **Fase 1** (PR \#21): reglas, crear orden con validaciones de franja, anticipación, plazo y unidades libres, y consulta de las propias. **Fase 2** (PR \#23 y \#28): bandeja, detalle para administradores, unidades libres por línea, aprobar con asignación de unidades y ajuste horario, rechazar y cancelar, con concurrencia probada y migración `0011`. Funciones públicas para `inventory`: `unidades_libres`, `ocupacion_de_unidades`, `historial_de_unidad` y `reservas_futuras_de_unidad` |
| Implementado (frontend, en `develop`) | Tipos, `loansApi` y carrito conectado al catálogo (PR \#18); formulario de solicitud con aval, "Mis solicitudes" y Bandeja de Validaciones (PR \#24), con el rediseño de SPEC-10 (PR \#28, aval U2 del 2026-11-24) |
| En curso | Fase 3, mostrador: spec v1.0.3 aprobada (Docs PR \#52); backend en `develop` (PR \#49: entrega, devolución, cancelación forzada y migración `0022`); sigue la pantalla "Gestión de Entregas". Horario por sede (T1.13) en `develop` (backend PR \#47, frontend PR \#39) |
| Pendiente | Fase 3: la pantalla "Gestión de Entregas" (PRE-13 y PRE-17 en el frontend). Fase 4: no retiro con `procesar-vencimientos` (PRE-08, con su línea en `deploy/crontab`, X1 de SPEC-11), calendario maestro (PRE-16) y panel docente (PRE-20, espera C3). Renovación de notebooks (PRE-11, T1.14). Notificaciones de cada transición (T2.13 y T3.10; `crear_notificacion` ya está en `develop`, backend PR \#54) |
| Deuda registrada | En `MEMORY.md` §4: DT-20 (estado de la unidad duplicado con `inventory`): ya se respeta al aprobar; se termina de cerrar en la Fase 3, cuando la entrega y la devolución usen `marcar_unidad_prestada` y `liberar_unidad`. DT-16 se cerró con la aprobación de SPEC-05 y DT-17 y DT-18 en el PR \#16 |

**Siguiente:** backend de la Fase 3 (`feat/loans-mostrador`, migración `0022_loans_ciclo_entrega`) y pantalla "Gestión de Entregas" (`feat/loans-entregas`).

**Prompt de arranque:**

```
Trabajo en PrestaMeDios como Perfil 3 (Préstamos y concurrencia).
Leé completos docs/constitution.md, AGENTS.md, MEMORY.md y docs/perfiles.md antes de actuar.
Mi módulo es loans (backend y frontend). Requisitos: PRE-03…11, PRE-13, PRE-15…18, PRE-20.
El módulo ya tiene contratos, modelos y la migración 0009 en develop, sin lógica, y su spec
está en specs/05-loans-prestamos/spec.md (BORRADOR). Trabajá sobre ese spec hasta que yo lo
apruebe; resuelve DT-16 a DT-20 de MEMORY.md. Usá get_current_user,
RolUsuario, AppError y obtener_parametro del proyecto; no definas usuarios, roles ni
formatos de error propios. No modifiques inventory ni otros módulos: lo que necesites de
ellos va como ítem de coordinación. No escribas código hasta que yo apruebe el spec.
```

---

### Perfil 4 — Espacios

**Responsabilidades:** espacios reservables por sede, solicitudes de reserva concurrentes en estado pendiente, aprobación con rechazo automático de solapadas, bloqueos administrativos de días o franjas, horario operativo y calendario interactivo.

> "Infraestructura" en este perfil significa **infraestructura física** (Aula-Estudio, Isla de Edición), como la usa el ERS. El despliegue (Docker, CI, servidores) es del Perfil 1\. En el código sólo aparece como la etiqueta de OpenAPI "Espacios e Infraestructura" del módulo `spaces`.

| Estado | Detalle |
| :---- | :---- |
| Implementado | Modelos y contratos de `Espacio`, `ReservaEspacio` y `BloqueoEspacio`; `EXCLUDE USING gist` con `tsrange` para reservas `Aprobada`/`En_Uso`; validaciones de horario, anticipación, ventana máxima, bloqueos y duplicados; transiciones (`Pendiente` → `Aprobada`/`Rechazada`/`Cancelada`, `Aprobada` → `En_Uso`, `En_Uso` → `Finalizada`); disponibilidad sin identidad de otros usuarios. Frontend: calendario conectado a la API, bandeja de aprobación, bloqueos y alta de espacios |
| Pendiente | Horario por sede en las reservas (H1 de SPEC-09; cierra DT-33 con H3) · notificaciones de reservas (C-N02, T4 de SPEC-08) · conciliar `tasks.md` de SPEC-08 con el código · DT-09 (estados como `ENUM` de PostgreSQL) · rehabilitar fechas bloqueadas (GLO-04) · Isla de Digitalización (requisito futuro) |

**Prompt de arranque:**

```
Trabajo en PrestaMeDios como Perfil 4 (Espacios).
Leé completos docs/constitution.md, AGENTS.md, MEMORY.md y docs/perfiles.md antes de actuar.
Mi módulo es spaces (backend y frontend). Requisitos: RES-01…05, GLO-02, GLO-04.
El módulo ya integra autenticación y alcance de sede (SPEC-02): respetá spaces/service.py
y los criterios AC-31…AC-39 de specs/02-integracion-seguridad-cuenta/spec.md.
No modifiques módulos de otros perfiles: si hace falta un cambio ahí, registralo como
ítem de coordinación. Seguí el flujo SDD: primero un spec en specs/ en estado BORRADOR,
y no escribas código hasta que yo lo apruebe.
```

---

### Perfil 5 — Comunicaciones e IA

**Responsabilidades:** portal estático, comunicados segmentados por sede o globales, centro de notificaciones (campanita), alertas de vencimiento y el asistente de IA (MCP) que consume la API REST.

| Estado | Detalle |
| :---- | :---- |
| Implementado | SPEC-06 v1.1.1 `APROBADO`. Fase A (comunicados y portal, NOV-01 y NOV-02) en `develop` (backend PR \#22, frontend PR \#12), con la portada de SPEC-10 (backend PR \#53). Fase B: `crear_notificacion` y notificaciones personales (NOV-04) en el backend (PR \#54) |
| Pendiente | Campanita con notificaciones reales (frontend PR \#38, en revisión) · Fase C de SPEC-06 (correo y alertas, NOV-03) · horario por sede en el portal (H3 de SPEC-09) · SPEC-07 y el módulo `assistant` (IA-01…03; decisión D2 de la planificación) |
| Límites | El asistente **nunca** accede a la base de datos: usa los mismos endpoints REST que el frontend, con la sesión del usuario (Constitución P2.3). Aunque IA-02 del ERS diga "acceso de lectura a la base de datos", prevalecen la Constitución y la sección de Arquitectura del ERS. Las consultas de stock y disponibilidad se apoyan en los endpoints de `inventory` y `spaces` (y en los futuros de `loans`). Si hace falta un endpoint nuevo, se pide al perfil dueño como ítem de coordinación |

**Prompt de arranque:**

```
Trabajo en PrestaMeDios como Perfil 5 (Comunicaciones e IA).
Leé completos docs/constitution.md, AGENTS.md, MEMORY.md y docs/perfiles.md antes de actuar.
Mis módulos son notifications y assistant (backend y frontend). Requisitos: NOV-01…04, IA-01…03.
El asistente nunca accede a la base de datos: consume la API REST con la sesión del usuario.
Comunicados y notificaciones respetan el aislamiento de sede (SUPERADMIN puede emitir globales).
No modifiques módulos de otros perfiles: si necesitás un endpoint o un evento de ellos,
registralo como ítem de coordinación. Seguí el flujo SDD: primero un spec en specs/ en
estado BORRADOR, y no escribas código hasta que yo lo apruebe.
```

---

## 5\. Interfaces entre perfiles (a definir en los specs)

| Interfaz | Entre | Propuesta | Se define en |
| :---- | :---- | :---- | :---- |
| Estado de la unidad física | Perfil 2 ↔ Perfil 3 | Una única fuente de verdad. `loans` no presta unidades en `mantenimiento` o `baja`, y la entrega o devolución actualiza la unidad mediante una función pública de `inventory` (DT-20). **Lado de `inventory` publicado** (SPEC-04): `unidades_asignables`, `unidad_es_asignable`, `marcar_unidad_prestada`, `liberar_unidad` | Spec de `loans` (SPEC-05) |
| Disponibilidad del catálogo (PRE-01) | Perfil 2 ← Perfil 3 | `loans` expone una función de lectura de ocupación por unidad y período | Spec de `loans` |
| Historial y panel del usuario (USR-06, USR-07, USR-08) | Perfil 1 ← Perfiles 3 y 4 | `loans` y `spaces` exponen funciones de lectura de las solicitudes de un usuario (`loans`: `ordenes_de_usuario`, SPEC-05 §10.2) | Spec del Perfil 1 |
| Días hábiles y cierres (GLO-03, PRE-06) | Perfil 1 → Perfiles 3 y 4 | `app/modules/config/calendario.py`: `dia_no_habil(db, sede, dia) -> str \| None` (el motivo, o `None` si es hábil), `dias_no_habiles(db, sede, desde, hasta) -> dict[date, str]` y `siguiente_dia_habil(db, sede, dia) -> date`. Incluyen los fines de semana; sin `commit` y con dos consultas como máximo. En el frontend, `obtenerDiasNoHabiles(sede, desde, hasta)` de `features/config/services/diasNoHabilesApi.ts`, para `infoDia` de `DatePicker` y `GrillaMes`. Las usan `loans` (CD-01) y, si lo adopta, `spaces` (CD-02). **En PR** (backend PR #66, frontend PR #49), falta mergear | SPEC-15 |
| Auditoría global (USR-08) | Perfil 1 ← Perfiles 3 y 4 | `loans/service.py` y `spaces/service.py` definen `movimientos(db, *, sedes, desde, hasta, persona_id=None, antes_de=None, limite=50) -> list[Movimiento]`, con el contrato y los tipos de `app/core/auditoria.py`: del más nuevo al más viejo, `[desde, hasta)`, `antes_de` **inclusive**, a lo sumo `limite`, sin `commit` y sin datos personales en el `resumen`. `sedes=None` es sin filtro. `clave_orden` no se repite dentro de su tipo: si un tipo sale de varias tablas, `id * 10 + n`. `audit` la encuentra sola, sin cambios de su lado; mientras falte, el panel avisa "Sin datos de…". `loans`: `ORDEN` y `ENTREGA` (CH-04); `spaces`: `RESERVA` y `BLOQUEO` (CH-05) y las transiciones con actor (CH-06). Ejemplo: `users/auditoria.py`. **En revisión** (backend PR #65) | SPEC-14 (Fase C) |
| Horario y correo de contacto por sede (GLO-02, GLO-03) | Perfiles 3, 4 y 5 ← Perfil 1 | `config/service.py` expone `datos_de_sede(db, sede)` y `datos_de_sedes(db)` → `DatosSede(sede, horario_apertura, horario_cierre, correo_contacto)`, en una consulta y sin `commit`; `correo_contacto` es `None` mientras no se configure. El frontend usa `GET /api/v1/config/sedes` con `obtenerDatosSedes()`. **Publicada** (backend PR #35, frontend PR #26, 2026-11-11). `loans` ya la usa (H2, T1.13, backend PR #47, 2026-11-25). Falta que `spaces` (H1) y el portal (H3) dejen de leer `horario.apertura` y `horario.cierre`; hasta entonces el horario por sede no rige en las reservas ni en el portal (EC-51) | SPEC-09 (Fase A) |
| Datos públicos de usuarios | Perfiles 3 y 4 ← Perfil 1 | `users/service.py` expone `datos_publicos_por_ids(db, ids)` → `{id: DatosPublicosUsuario(id, nombre, apellido)}`, sin DNI, email ni teléfono (P6). No filtra por sede: quien llama sólo pasa ids que ya puede mostrar. **Publicada** (backend PR #18): la usan `loans` (K2) y `notifications`; falta `spaces` (K1) | SPEC-03 (Fase A) |
| Archivos (aval PRE-05) | Perfil 3 ← Perfil 1 | `files/service.py` expone `vincular_archivo` (dentro de la transacción del llamador, sin `commit`), `abrir_archivo` y `respuesta_descarga`. **Publicada** (backend PR #26); falta que `loans` reemplace el `422 AVAL_REQUERIDO` (K3) | SPEC-03 (Fase B2) |
| Transporte de correo | Perfil 5 ← Perfil 1 | `core/email.py` expone `enviar_correo(TipoCorreo.NOTIFICACION, destinatario, {"titulo", "mensaje"})` y `ErrorEnvioCorreo`. **Publicado** (backend PR #29); lo usa la Fase C de SPEC-06 (K6, C-N03) | SPEC-03 (Fase B1) |
| Notificaciones (NOV-03, NOV-04, PRE-17) | Perfiles 3 y 4 → Perfil 5 | `notifications/service.py` expone `crear_notificacion` y `crear_notificaciones`, dentro de la transacción del llamador y sin `commit` (SPEC-06 §6). **Publicada** (backend PR #54); falta que `loans` (T2.13, T3.10) y `spaces` (C-N02) la llamen | SPEC-06 (Fase B) |
| Endpoints para el asistente (IA-02, IA-03) | Perfil 5 ← Perfiles 2, 3 y 4 | El asistente usa los endpoints existentes; los nuevos los implementa el perfil dueño | Spec de `assistant` |

---

## 6\. Flujo de Git

- Ramas: `main` (entregas), `staging` (preproducción), `develop` (integración), `feat/<tema>` y `fix/<tema>` desde `develop`.  
- Todo entra por Pull Request hacia `develop` con al menos una revisión. Commits con *Conventional Commits* en español: `feat(loans): …`.  
- Flujo en ClickUp: Backlog → En Desarrollo → Code Review → QA.  
- El agente **no** hace commit, push ni merge sin un pedido explícito.

---

## 7\. Historial

| Versión | Fecha | Cambio |
| :---- | :---- | :---- |
| 1.6.4 | 2026-12-24 | Estado del Perfil 1 (§4): SPEC-14 Fase B verificada |
| 1.6.3 | 2026-12-24 | Contrato de los días hábiles (§5, SPEC-15 CD-01 y CD-02); estado del Perfil 1 (§4): SPEC-15 implementado |
| 1.6.2 | 2026-12-24 | Contrato `movimientos` de la auditoría (§5, SPEC-14 CH-04 y CH-05); estado del Perfil 1 (§4): SPEC-14 Fase C, SPEC-15 y lo que falta de D-05 de SPEC-11 |
| 1.6.1 | 2026-12-22 | Estado del Perfil 1 (§4) al día: SPEC-09 v1.1.0, SPEC-12 Fase B, SPEC-13 y SPEC-14 Fase A en PR; SPEC-15 aprobado |
| 1.6.0 | 2026-12-01 | Estado de los cinco perfiles al día con `develop` y los PR al 2026-12-01 (§4): SPEC-11 bloques A a D y SPEC-12 Fase A del Perfil 1; SPEC-04 completo; Fase 3 de `loans` con el backend en `develop`; SPEC-06 Fases A y B (pedido D-02 del Perfil 5). Interfaz de notificaciones publicada (§5). La cabecera vuelve a coincidir con el historial (decía 1.4.0) |
| 1.5.0 | 2026-11-22 | SPEC-11 (despliegue y CI) aprobado (Perfil 1): pendiente del Perfil 1 al día (§4) |
| 1.4.1 | 2026-11-24 | Perfil 3 al día: aval y frontend de las Fases 1 y 2 en `develop`; siguen el horario por sede y la Fase 3 |
| 1.4.0 | 2026-11-18 | Cierre de SPEC-09 (Perfil 1): teléfono obligatorio implementado; DT-33 y DT-34 como pendientes del Perfil 1 (§4). La interfaz del horario por sede (§5) sigue esperando H1…H3 |
| 1.3.0 | 2026-11-12 | SPEC-09 Fase A en `develop` (Perfil 1): interfaz "Horario y correo de contacto por sede" publicada (§5) y en "Lo que ya existe" (§2); estado del Perfil 1 al día (§4). La cabecera vuelve a coincidir con el historial (decía 1.2.0) |
| 1.2.1 | 2026-11-11 | Perfil 3 al día (SPEC-05 aprobado, Fases 1 y 2 en `develop`, aval en curso); el Perfil 2 ya no depende de `loans` para su Fase C |
| 1.2.0 | 2026-11-10 | Cierre de SPEC-03 (Perfil 1): estado del Perfil 1 al día (§4); `datos_publicos_por_ids`, `files` y el transporte de correo en "Lo que ya existe" (§2) y como interfaces publicadas (§5) |
| 1.1.0 | 2026-11-02 | Estado al día con `develop`: Perfil 2 con SPEC-04 Fase A implementada; Perfil 3 con endpoints protegidos (`501`) y SPEC-05 en borrador; Perfil 1 con SPEC-03 por fases; nueva interfaz "Datos públicos de usuarios" (§5) |
| 1.0.0 | 2026-10-23 | Versión inicial. Adapta el documento "Perfiles de tareas v1" (externo) a la asignación de `AGENTS.md` y al código: los requisitos del Módulo 3 de Préstamos quedan en `loans`; el Perfil 1 asume USR-06…09, GLO-05, GLO-06 y el despliegue; se corrigen los roles (cuatro), el horario (configurable) y la autenticación (`Depends`); se aclara que "infraestructura" es física; se incorpora el flujo SDD |

&nbsp;