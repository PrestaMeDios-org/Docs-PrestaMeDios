# SPEC-13 — Llamados de atención, faltas y suspensión automática; delegación temporal del Superadministrador

| Campo | Valor |
| --- | --- |
| **ID** | SPEC-13 |
| **Perfil responsable** | Perfil 1 — Identidad, Usuarios, Permisos, Configuración Global y Despliegue |
| **Estado** | `APROBADO` — la v1.2.0 (respuesta de la referente a Q-06, §11.1) la aprueba el Perfil 1 al mergear su PR; v1.1.0 el 2026-12-22 por el Perfil 1, con las respuestas de la referente (§11.1) y D-14…D-16. Aprobación original: 2026-12-01 por el Perfil 1, con las recomendaciones de §11.3 (D-01…D-13) y las propuestas de §11.2 (Q-07 y Q-08; ADR-030) |
| **Versión** | 1.2.0 |
| **Requisitos cubiertos** | **USR-09** (llamados de atención, faltas y suspensión automática, ADR-022 d, e y f) · **GLO-01** (delegación temporal del rol de Superadministrador, ADR-022 g) · **GLO-03** (cantidades de las sanciones como parámetros) |
| **Responde a** | C20 de SPEC-05 (quién registra el llamado de atención en una devolución demorada o un no retiro) · D-10 de SPEC-09 (la delegación va en un spec propio) · §6.4 de SPEC-06 (tipos `LLAMADO_ATENCION` y `SANCION`) · ADR-026 (en la demo, la delegación fue un cambio de rol manual) |
| **Depende de** | SPEC-01 v1.0.0 y SPEC-02 v1.0.1 (estados de cuenta, `token_version`, jurisdicción), SPEC-09 v1.0.0 (`config`), `IMPLEMENTADO`. SPEC-06 v1.1.1: Fase B (`crear_notificacion`, en `develop`, backend PR #54) y **Fase C** (`por_correo`, sin implementar) para el aviso por correo de §5.6 |
| **Módulos afectados** | Backend: `users` (modelos, servicio, router, CLI y migración `0024`), `config` (claves nuevas en la migración), `app/core/deps.py` (vencimiento de la delegación en cada pedido), `deploy/crontab` · Frontend: `features/users` (ficha, sanciones, delegación) y `features/auth` (aviso de delegación) |
| **Módulos ajenos** | No se modifica ninguno. Lo que necesitan de otros perfiles va como coordinación (§12): tipos de notificación en `notifications` (Perfil 5), llamada a `registrar_llamado_de_atencion` desde `loans` e indicador en el panel docente (Perfil 3) |
| **Constitución** | v1.1.0 |
| **Plan y tareas** | `specs/13-sanciones-delegacion/plan.md` y `tasks.md` (v1.0.0, `APROBADO` el 2026-12-01) |

> **Regla SDD:** spec `APROBADO`. Un cambio de alcance o de contrato se propone como versión nueva y vuelve a aprobarse. Si una respuesta de la referente cambia una regla (no sólo un valor por defecto), se hace una versión nueva.

> **Numeración:** el 07 está reservado para `assistant` (Perfil 5) y el 10, el 11 y el 12 ya existen, así que este spec es el 13. Sigue la numeración del dominio de identidad (SPEC-01, 02, 03, 09 y 12): `AC-138…`, `RN-100…`, `EC-67…`, `NFR-29…`. Decisiones `D-01…` y preguntas `Q-01…` propias. La coordinación usa `CS-01…` para no chocar con `C` (SPEC-05), `C-N` (SPEC-06), `K` (SPEC-03), `H` (SPEC-09 y 12), `U` (SPEC-10) y `X` (SPEC-11). La migración es la `0024`, porque la `0023` está reservada para la Fase B de SPEC-12. La v1.1.0 sigue después de SPEC-14: `RN-137` y `RN-138`, `AC-191…AC-197`, `EC-81…EC-83`; la v1.2.0 suma `AC-209` y `AC-210`.

---

## 0. Resumen ejecutivo

Dos reglas que pidió el Laboratorio en la entrevista del 16/10 (ADR-022) y que hoy no existen en el sistema:

- **Fase A — Sanciones (USR-09).** El administrador registra **llamados de atención** a estudiantes y docentes, con un motivo obligatorio. Cada `sanciones.llamados_por_falta` llamados (3) se convierten en una **falta**. Con una falta, el administrador decide si suspende; al llegar a `sanciones.faltas_para_suspension` faltas (2), la cuenta se **suspende sola** por `sanciones.dias_suspension` días (30). Romper o perder un equipo es una **falta directa**, sin pasar por los llamados. Las faltas no vencen por plazo: el contador arranca de cero cada **año calendario**. El administrador puede levantar la suspensión antes. Cada llamado, falta y suspensión se le avisa a la persona (campanita ya; correo con la Fase C de SPEC-06). La ficha muestra un **semáforo** (verde, amarillo, rojo) que el docente puede consultar, sólo de los estudiantes, sin ver los motivos. La suspensión reutiliza lo que ya existe (`SUSPENDIDO`, `suspendido_hasta`, fin automático al iniciar sesión, revocación con `token_version`).
- **Fase B — Delegación temporal (GLO-01).** Un Superadministrador **titular** delega su rol en un Administrador Local hasta una fecha. Mientras dura, el delegado **es** `SUPERADMIN` en la base (rol y sede), así que todos los módulos lo tratan igual sin cambiar una línea. Al vencer o al revocarse, vuelve a su rol y su sede. La delegación queda en una tabla con historial; el delegado no puede delegar, ni tocar a otros Superadministradores, ni cambiar roles a `SUPERADMIN`.

Cada fase es un PR de backend y uno de frontend. La A no depende de la B.

---

## 1. Alcance

### 1.1 Dentro del alcance

| # | Capacidad | Requisitos | Fase |
| --- | --- | --- | --- |
| A1 | Registrar un llamado de atención con motivo, opcionalmente asociado a una orden de `loans` | USR-09 | A |
| A2 | Conversión automática de llamados en falta (RN-101) | USR-09 | A |
| A3 | Suspensión decidida por el administrador con una falta, por la duración configurada (RN-103) | USR-09 | A |
| A4 | Suspensión automática al llegar a la cantidad de faltas configurada (RN-104) | USR-09 | A |
| A5 | Levantar la suspensión antes de tiempo, conservando el historial (reutiliza `PATCH /users/{id}/estado`) | USR-09 | A |
| A6 | Anular un llamado registrado por error, mientras no forme parte de una falta (RN-106) | USR-09 | A |
| A7 | Historial disciplinario en la ficha (administradores) y en el perfil propio (estudiante o docente) | USR-09, P6 | A |
| A8 | Semáforo disciplinario, consultable por el docente sin motivos (RN-107) | USR-09 | A |
| A9 | Aviso de cada llamado, falta y suspensión con `crear_notificacion` (campanita) y por correo cuando exista la Fase C de SPEC-06 | USR-09, ADR-022 f | A |
| A10 | Función pública `registrar_llamado_de_atencion` para `loans` (responde C20) | USR-09 | A |
| A12 | Registrar una falta directa por rotura o pérdida de un equipo, y anularla si fue un error (RN-137, RN-138) | USR-09 | A |
| A11 | Claves `sanciones.*` en `config` (GLO-03) | GLO-03 | A |
| B1 | Delegar el rol de Superadministrador en un Administrador Local hasta una fecha | GLO-01 | B |
| B2 | Revocar la delegación antes de que venza | GLO-01 | B |
| B3 | Vencimiento automático: en cada pedido del delegado, al iniciar sesión y con una tarea programada (RN-114) | GLO-01 | B |
| B4 | Límites del delegado (RN-112) | GLO-01, P4 | B |
| B5 | Historial de delegaciones y aviso visible al delegado | GLO-01, USR-08 | B |

### 1.2 Fuera del alcance

| Tema | Dónde va |
| --- | --- |
| Que `loans` registre llamados automáticamente por demora o no retiro | Perfil 3, con la función de A10 (CS-03). La referente confirmó que los dos cuentan como llamado (Q-05) |
| Plantillas y envío por correo de los avisos | Perfil 5: tipos nuevos en `notifications` (CS-01) y Fase C de SPEC-06 (CS-02) |
| Panel docente donde se ve el semáforo de los alumnos (PRE-20) | Perfil 3 (CS-04); este spec publica la lectura |
| Modo de sólo lectura para el suspendido | Sigue D-08 de SPEC-01: el suspendido no inicia sesión |
| Delegaciones parciales (por sede o por permiso) | No las pidió el Laboratorio |
| Auditoría global de acciones del delegado (USR-08) | Spec de USR-06…08 |

---

## 2. Estado actual

### 2.1 Verificado en `develop` (backend, 2026-12-01)

| Tema | Estado |
| --- | --- |
| Estados de cuenta | `EstadoCuenta` con `SUSPENDIDO`; transiciones en `users/service.py:58` (`ACTIVO → SUSPENDIDO` revoca sesiones con `token_version`; `SUSPENDIDO → ACTIVO` no) |
| Duración de la suspensión | `usuarios.suspendido_hasta` con `CHECK suspension_coherente`; `PATCH /users/{id}/estado` lo acepta opcional (sin él, la suspensión es indefinida) |
| Fin de la suspensión | Automático **al iniciar sesión** (`autenticar`, `users/service.py:232`), con `MOTIVO_FIN_SANCION` y `actor_id = NULL` en `usuarios_historial_estado` |
| Login de un suspendido | `403 CUENTA_SUSPENDIDA` con `suspendido_hasta` (SPEC-01 EC-01) |
| Jurisdicción | `_en_jurisdiccion` y `ROLES_GESTIONABLES_POR_ADMIN_LOCAL` (`ESTUDIANTE`, `DOCENTE`); fuera de alcance, `404` |
| Rol y sede | `usuarios.rol` y `usuarios.sede` con `CHECK ck_usuarios_sede_segun_rol` (`SUPERADMIN` sin sede, el resto con sede). Cambio manual con `PATCH /users/{id}` (`editar_por_admin`), que prohíbe cambiarse el propio rol y exige coherencia rol–sede (`422 ALCANCE_INCOHERENTE`) |
| Último Superadministrador | `cambiar_estado` impide desactivar al último `SUPERADMIN` activo (`409 ULTIMO_SUPERADMIN`) |
| Autorización | `deps.py` lee el usuario de la base en cada pedido; `resolver_alcance_sede`, `puede_ver_sede`, `sede_para_alta` y `require_roles` miran `usuario.rol` |
| Notificaciones | `crear_notificacion` en `develop` (backend PR #54); los tipos `LLAMADO_ATENCION` y `SANCION` y el parámetro `por_correo` están anunciados en SPEC-06 §6.4 pero no existen |
| Migraciones | Cabeza `0022_loans_ciclo_entrega`; la `0023` la reserva SPEC-12 Fase B |

### 2.2 Brechas

- No hay dónde guardar llamados ni faltas, ni parámetros de sanciones.
- La suspensión por sanción no avisa al estudiante ni toma la duración de `config`.
- La "delegación" de la demo fue un cambio de rol manual: no vence, no se puede revocar como tal, no guarda la sede original y el delegado podía nombrar otros Superadministradores.

---

## 3. Actores

| Actor | Fase A | Fase B |
| --- | --- | --- |
| `SUPERADMIN` titular | Registra, anula y suspende en ambas sedes | Delega, revoca y ve el historial |
| `SUPERADMIN` delegado | Igual que el titular | No delega ni revoca (RN-112) |
| `ADMIN_LOCAL` | Registra, anula y suspende en su sede | Puede recibir una delegación |
| `DOCENTE` | Sujeto de las sanciones; ve su propio historial y, de los demás, sólo el semáforo de los estudiantes de su sede (RN-107) | — |
| `ESTUDIANTE` | Sujeto de las sanciones; ve su propio historial | — |
| Sistema | Convierte llamados en falta, suspende y levanta por vencimiento | Vence la delegación |

---

## 4. Parámetros (`config`, GLO-03)

Se agregan en la migración `0024` con el mecanismo de `parametros_globales` (tipo, rango, historial). Los edita el `SUPERADMIN` desde el panel de parámetros que ya existe.

| Clave | Tipo | Defecto | Rango | Pregunta |
| --- | --- | --- | --- | --- |
| `sanciones.llamados_por_falta` | `ENTERO` | 3 | 1–10 | ADR-022 d |
| `sanciones.faltas_para_suspension` | `ENTERO` | 2 | 1–10 | ADR-022 d |
| `sanciones.dias_suspension` | `ENTERO` | 30 | 1–180 | Q-03: "1 mes" |
| `delegacion.max_dias` | `ENTERO` | 90 | 1–180 | Q-07: respuesta de la referente |

La v1.1.0 **quita** `sanciones.vigencia_faltas_dias`: la ventana móvil en días no puede expresar el año calendario (RN-102, D-14). Se quita de la `0024`, que todavía no está en `develop`. Una base de desarrollo que ya aplicó la `0024` de los PR borradores tiene que bajar a la `0023` y volver a subir.

Cambiar un parámetro no recalcula el pasado: rige para los llamados y las faltas que se registren después (RN-108).

---

## 5. Fase A — Llamados de atención, faltas y suspensión (USR-09)

### 5.1 Reglas de negocio

- **RN-100 (quién y a quién).** Registran llamados el `ADMIN_LOCAL` (usuarios de su sede) y el `SUPERADMIN`. El sujeto es un `ESTUDIANTE` o un `DOCENTE` (Q-06) en estado `ACTIVO` o `SUSPENDIDO`; las reglas y las cantidades son las mismas para los dos. Un usuario fuera de jurisdicción o de otro rol responde `404 USUARIO_NO_ENCONTRADO`, como el resto de `users` (P6). El motivo es obligatorio (1–500 caracteres).
- **RN-101 (de llamados a falta).** Al registrar un llamado, si los llamados **pendientes** del usuario (no anulados y sin falta) llegan a `sanciones.llamados_por_falta`, en la misma transacción se crea una **falta** y esos llamados quedan asociados a ella. El contador de pendientes vuelve a cero (Q-01).
- **RN-102 (faltas vigentes).** Una falta está vigente si no se usó para una suspensión automática (RN-104), no está anulada (RN-138) y se creó en el **año calendario en curso**, en la zona horaria del laboratorio (`ZONA_HORARIA_LAB`, Q-02). El 1 de enero a las 00:00 el contador arranca de cero sin ningún proceso: se calcula al leer. Las faltas de años anteriores siguen en el historial, como no vigentes. Los llamados pendientes **no** se reinician con el año (Q-09, valor por defecto).
- **RN-103 (suspensión decidida).** Con al menos una falta vigente, el administrador puede suspender con `POST /users/{id}/sanciones/suspender` y un motivo. La cuenta pasa a `SUSPENDIDO` hasta `ahora + sanciones.dias_suspension`, revoca sus sesiones (`token_version`, como hoy) y registra la transición en `usuarios_historial_estado` con el actor. Sin falta vigente responde `409 SIN_FALTA_VIGENTE`: la suspensión manual sin falta sigue existiendo en `PATCH /users/{id}/estado` (USR-04), sin aviso de sanción.
- **RN-104 (suspensión automática).** Si una falta nueva, creada por RN-101 o por RN-137, hace que las faltas vigentes lleguen a `sanciones.faltas_para_suspension`, en la misma transacción la cuenta pasa a `SUSPENDIDO` por `sanciones.dias_suspension` días, con motivo `"Suspensión automática por acumulación de faltas (USR-09)."` y quien registró el último llamado o la falta directa como actor. Esas faltas quedan **usadas** por la suspensión y dejan de contar (Q-04). Si la cuenta ya estaba suspendida, el llamado y la falta se registran pero la suspensión no se extiende (D-05).
- **RN-105 (levantar).** Levantar antes de tiempo es la transición existente `SUSPENDIDO → ACTIVO` de `PATCH /users/{id}/estado`, con motivo. No borra llamados, faltas ni suspensiones. El fin por vencimiento sigue siendo el de `autenticar` (SPEC-01 AC-18) y, además, lo aplica la tarea programada de §5.5 para que el semáforo no muestre rojo de más.
- **RN-106 (anular).** Un llamado **pendiente** se puede anular con motivo (por quien tenga jurisdicción). Uno que ya forma parte de una falta no se anula: el administrador levanta la suspensión si corresponde (D-06). Anular no borra la fila: guarda `anulado_en`, `anulado_por_id` y `motivo_anulacion`.
- **RN-107 (semáforo).** `verde`: sin llamados pendientes ni faltas vigentes. `amarillo`: algún llamado pendiente o alguna falta vigente, sin suspensión. `rojo`: cuenta `SUSPENDIDO`. Los administradores ven el de los estudiantes y docentes de su jurisdicción. El docente sólo ve el color de los estudiantes de su sede, no el de otros docentes (Q-11); nunca los motivos, las fechas ni las cantidades (P6). Los umbrales se resolvieron con Q-08 (amarillo desde el primer llamado pendiente) y lo que ve el docente con D-07.
- **RN-108 (parámetros).** Se leen con `obtener_parametro` al registrar cada llamado; nunca se codifican (P8). Un cambio no recalcula faltas ni suspensiones existentes.
- **RN-109 (concurrencia).** Registrar un llamado, suspender, anular y la suspensión automática bloquean primero la fila del usuario (`_bloquear`, `FOR UPDATE`), así dos llamados simultáneos no crean dos faltas ni se saltean una.
- **RN-110 (aviso).** Cada llamado, falta y suspensión llama a `crear_notificacion` dentro de la misma transacción (SPEC-06 RN-N10), con `por_correo=True` cuando exista la Fase C (CS-02). La campanita del suspendido sólo se ve al volver; por eso el correo es el canal principal (ADR-022 f). El texto nunca incluye DNI, correo ni teléfono, y el motivo sólo lo ve el destinatario.
- **RN-111 (historial).** Las cuentas suspendidas o dadas de baja conservan su historial (USR-09). Las tablas nuevas no se borran en cascada con el usuario: `ON DELETE RESTRICT` (las cuentas nunca se borran físicamente).

- **RN-137 (falta directa).** Romper o perder un equipo es una falta, sin llamados previos. La registra el `ADMIN_LOCAL` (usuarios de su sede) o el `SUPERADMIN` (Q-10), con motivo obligatorio (1–500 caracteres) y, si corresponde, la orden. Valen las mismas reglas de sujeto y jurisdicción de RN-100, el bloqueo de RN-109 y los avisos de RN-110 (`SANCION_FALTA`). No toca los llamados pendientes: siguen sumando para RN-101. Si con ella se llega a `sanciones.faltas_para_suspension`, rige RN-104 en la misma transacción.
- **RN-138 (anular una falta directa).** Una falta directa vigente se puede anular con motivo, igual que un llamado (RN-106): guarda quién, cuándo y por qué, y deja de contar. No se anula una falta usada en una suspensión, una ya anulada ni una formada por llamados (`409 FALTA_NO_ANULABLE`, D-06).

### 5.2 Modelo y migración `0024_users_sanciones`

**`llamados_atencion`**

| Columna | Tipo | Notas |
| --- | --- | --- |
| `id` | `bigint` identity, PK | |
| `usuario_id` | FK `usuarios.id` | `NOT NULL`, `ON DELETE RESTRICT`, índice |
| `motivo` | `varchar(500)` | `NOT NULL`, `CHECK (length(btrim(motivo)) > 0)` |
| `orden_id` | `integer` | Opcional, **sin FK** (es de `loans`; sólo orienta, D-03) |
| `registrado_por_id` | FK `usuarios.id` | `NULL` si lo registró un proceso; `ON DELETE SET NULL` |
| `falta_id` | FK `faltas.id` | `NULL` mientras está pendiente |
| `anulado_en`, `anulado_por_id`, `motivo_anulacion` | | `CHECK` de coherencia: los tres juntos o ninguno; `CHECK (anulado_en IS NULL OR falta_id IS NULL)` |
| `creado_en` | `timestamptz` | `DEFAULT now()` |

**`faltas`**

| Columna | Tipo | Notas |
| --- | --- | --- |
| `id` | `bigint` identity, PK | |
| `usuario_id` | FK `usuarios.id` | `NOT NULL`, `ON DELETE RESTRICT`, índice |
| `usada_en_suspension_en` | `timestamptz` | `NULL` mientras cuenta para RN-104 |
| `motivo` | `varchar(500)` | `NULL` si la formaron llamados (RN-101); obligatorio y no vacío en una falta directa, que se distingue por tenerlo (RN-137) |
| `orden_id` | `integer` | Opcional, sin FK (D-03) |
| `registrado_por_id` | FK `usuarios.id` | `ON DELETE SET NULL` |
| `anulada_en`, `anulada_por_id`, `motivo_anulacion` | | Los tres juntos o ninguno; `CHECK (anulada_en IS NULL OR (motivo IS NOT NULL AND usada_en_suspension_en IS NULL))` |
| `creada_en` | `timestamptz` | `DEFAULT now()` |

Las suspensiones no tienen tabla propia: ya quedan en `usuarios_historial_estado` (estado, motivo, actor, fecha). Para distinguir una sanción de USR-09 de una suspensión administrativa se agrega `usuarios_historial_estado.origen` (`varchar(20)`, `NULL` o `'USR-09'`). La migración siembra las claves de §4 y es reversible (`downgrade` borra tablas, columna y claves).

### 5.3 Endpoints (`/api/v1/users`)

| Método y ruta | Quién | Qué hace |
| --- | --- | --- |
| `POST /{usuario_id}/llamados` | `ADMIN_LOCAL`, `SUPERADMIN` | Registra un llamado (`{motivo, orden_id?}`). `201` con el llamado y el `estado_disciplinario` resultante (incluye `falta_creada` y `suspendido_hasta` si hubo RN-101 o RN-104) |
| `PATCH /{usuario_id}/llamados/{llamado_id}/anulacion` | `ADMIN_LOCAL`, `SUPERADMIN` | Anula un llamado pendiente (`{motivo}`); `409 LLAMADO_NO_ANULABLE` si ya forma parte de una falta o está anulado |
| `POST /{usuario_id}/faltas` | `ADMIN_LOCAL`, `SUPERADMIN` | Registra una falta directa (`{motivo, orden_id?}`, RN-137). `201` con la falta y el `estado_disciplinario` (incluye `suspendido_hasta` si hubo RN-104) |
| `PATCH /{usuario_id}/faltas/{falta_id}/anulacion` | `ADMIN_LOCAL`, `SUPERADMIN` | Anula una falta directa (`{motivo}`, RN-138) |
| `POST /{usuario_id}/sanciones/suspender` | `ADMIN_LOCAL`, `SUPERADMIN` | Suspensión decidida (RN-103), `{motivo}` |
| `GET /{usuario_id}/disciplina` | `ADMIN_LOCAL`, `SUPERADMIN` | Historial completo: llamados (con anulados), faltas, suspensiones de origen USR-09 y semáforo |
| `GET /me/disciplina` | Todos | El propio historial, sin `registrado_por_id` ni datos de terceros |
| `GET /disciplina/semaforos?ids=1,2,3` | `DOCENTE`, `ADMIN_LOCAL`, `SUPERADMIN` | `{id: "verde" \| "amarillo" \| "rojo"}`; los ids fuera de jurisdicción o de administradores se omiten y, si pregunta un docente, también los de otros docentes (sin `403` ni `404`, para no revelar existencia) |

`UsuarioDetalle` y el directorio suman `estado_disciplinario` (color) para administradores.

### 5.4 Interfaz pública para otros módulos (`users/service.py`, responde C20)

```python
async def registrar_llamado_de_atencion(
    db: AsyncSession,
    usuario_id: int,
    *,
    motivo: str,
    orden_id: int | None = None,
    registrado_por_id: int | None = None,
) -> ResultadoLlamado:
    """Registra un llamado de atención (USR-09) en la transacción del llamador.

    - No hace ``commit`` ni ``rollback`` (como ``vincular_archivo``).
    - Bloquea la fila del usuario y aplica RN-101 y RN-104.
    - Llama a ``crear_notificacion`` con los avisos que correspondan.
    - No valida jurisdicción: quien llama ya operó sobre una orden de ese usuario.
    """

async def registrar_falta_directa(
    db: AsyncSession,
    usuario_id: int,
    *,
    motivo: str,
    orden_id: int | None = None,
    registrado_por_id: int | None = None,
) -> ResultadoFalta:
    """Registra una falta por rotura o pérdida (RN-137), con el mismo contrato que
    ``registrar_llamado_de_atencion``: sin ``commit`` y sin validar jurisdicción."""

async def semaforos_por_ids(db: AsyncSession, ids: Iterable[int]) -> dict[int, Semaforo]:
    """Color disciplinario de cada estudiante o docente (RN-107), sin motivos ni cantidades.

    No filtra por quién mira: para mostrárselo a un docente, usar
    ``GET /users/disciplina/semaforos``."""
```

### 5.5 Tarea programada

`python -m app.modules.users.cli procesar-sanciones` (idempotente): pasa a `ACTIVO` las suspensiones vencidas (igual que `autenticar`, con `MOTIVO_FIN_SANCION`) y, en la Fase B, vence las delegaciones (§6.4). Se agrega a `deploy/crontab` cada 5 minutos, junto a `procesar-vencimientos` de `loans` (X1 de SPEC-11).

### 5.6 Avisos (con `notifications`, CS-01 y CS-02)

| Evento | Tipo propuesto | Severidad | Claves de `datos` |
| --- | --- | --- | --- |
| Llamado registrado | `LLAMADO_ATENCION` | `NORMAL` | `motivo`, `pendientes`, `llamados_por_falta` |
| Falta creada | `SANCION_FALTA` | `CRITICA` | `faltas_vigentes`, `faltas_para_suspension` |
| Suspensión (decidida o automática) | `SANCION_SUSPENSION` | `CRITICA` | `motivo`, `hasta` (fecha legible en la zona del laboratorio) |

SPEC-06 §6.4 anunció un único `SANCION`; acá se proponen dos para que la plantilla no dependa de un `datos` variable (RN-N7). Lo decide el Perfil 5 (CS-01). **Hasta la Fase C de SPEC-06, los avisos llegan sólo a la campanita**: el suspendido no los ve hasta volver, así que la Fase A puede mergearse antes, pero USR-09 no se considera completo sin el correo.

### 5.7 Frontend (`features/users`)

- Ficha del usuario (administradores): semáforo, botón "Registrar llamado de atención" (motivo obligatorio), lista de llamados con "Anular", botón "Registrar rotura o pérdida" (avisa que es una falta directa), faltas con su motivo y "Anular" en las directas, suspensiones, y "Suspender" visible sólo con falta vigente. Si el registro dispara una falta o una suspensión, un aviso lo dice antes de cerrar el diálogo.
- Directorio: columna con el semáforo.
- Perfil propio de estudiantes y docentes: "Mi historial disciplinario".
- Docente: el semáforo como tooltip en el panel docente (lo monta el Perfil 3, CS-04).
- El login de un suspendido ya muestra "Tu cuenta está suspendida" con la fecha (SPEC-01).

---

## 6. Fase B — Delegación temporal del Superadministrador (GLO-01)

### 6.1 Reglas de negocio

- **RN-112 (quién).** Delega sólo un `SUPERADMIN` **titular** (sin delegación activa recibida) y `ACTIVO`. Recibe sólo un `ADMIN_LOCAL` `ACTIVO`; cualquier otro rol responde `422 DELEGADO_INVALIDO`. Un usuario tiene a lo sumo una delegación activa recibida (índice único parcial) y un titular a lo sumo una activa otorgada (D-09).
- **RN-113 (efecto).** Al delegar, en una transacción: se guarda la delegación con la `sede_original` del delegado, el delegado pasa a `rol = SUPERADMIN` y `sede = NULL`, y se incrementa su `token_version` (D-08). Desde ese momento **todos los módulos** lo tratan como Superadministrador sin cambios, porque leen `usuario.rol` de la base en cada pedido.
- **RN-114 (fin).** La delegación termina al llegar `vence_en`, al revocarla o si el delegado deja de estar `ACTIVO`. Al terminar: `rol = ADMIN_LOCAL`, `sede = sede_original`, `token_version + 1`, y la delegación guarda `finalizada_en` y `motivo_fin` (`VENCIDA`, `REVOCADA`, `CUENTA_INACTIVA`). Se aplica en tres lugares, todos idempotentes y con la fila del usuario bloqueada: (a) `deps.py`, si el usuario del token tiene una delegación con `vence_en <= ahora`, la termina, confirma y responde `401 TOKEN_REVOCADO`; (b) `autenticar`, igual que el fin de una suspensión; (c) `procesar-sanciones` (§5.5).
- **RN-115 (duración).** `vence_en` es obligatoria, futura y a lo sumo `delegacion.max_dias` días desde ahora (`422 DURACION_INVALIDA`). Se puede acortar (revocar) pero no extender: para extender se revoca y se delega de nuevo (D-10).
- **RN-116 (límites del delegado).** Mientras dure, el delegado no puede: delegar ni revocar; cambiar el rol o la sede de nadie hacia o desde `SUPERADMIN`; cambiar el estado de un `SUPERADMIN`; editar cualquier dato de otra cuenta `SUPERADMIN` (correo, contraseña o datos personales: con el correo o la contraseña podría entrar con esa cuenta y quedarse con el rol al terminar la delegación); crear cuentas `SUPERADMIN` con el alta directa (UC-06); editar los parámetros `delegacion.*`. Responde `403 PERMISO_INSUFICIENTE`. Todo lo demás lo hace como cualquier Superadministrador.
- **RN-117 (revocar).** Revoca el titular que delegó u otro `SUPERADMIN` titular. El delegado no puede revocarse a sí mismo (si quiere dejarlo, se lo pide al titular, D-11).
- **RN-118 (protecciones existentes).** `ULTIMO_SUPERADMIN` cuenta sólo titulares: desactivar al último titular responde `409` aunque haya un delegado. `PATCH /users/{id}` responde `409 DELEGACION_ACTIVA` si se intenta cambiar el rol o la sede de un delegado: primero se revoca. Suspender o desactivar al delegado termina la delegación (RN-114).
- **RN-119 (titular ausente).** Si el titular que delegó se desactiva, la delegación sigue hasta su vencimiento (el caso típico es que el titular no esté). Cualquier otro titular puede revocarla.

### 6.2 Modelo (migración `0026_users_delegacion`, D-12)

**`delegaciones_superadmin`**

| Columna | Tipo | Notas |
| --- | --- | --- |
| `id` | `bigint` identity, PK | |
| `delegante_id` | FK `usuarios.id` | `NOT NULL`, `ON DELETE RESTRICT` |
| `delegado_id` | FK `usuarios.id` | `NOT NULL`, `ON DELETE RESTRICT` |
| `sede_original` | `sede_enum` | `NOT NULL` |
| `motivo` | `varchar(300)` | Opcional ("Vacaciones de enero") |
| `inicio_en` | `timestamptz` | `DEFAULT now()` |
| `vence_en` | `timestamptz` | `NOT NULL`, `CHECK (vence_en > inicio_en)` |
| `finalizada_en` | `timestamptz` | `NULL` mientras está activa |
| `motivo_fin` | `varchar(20)` | `VENCIDA`, `REVOCADA`, `CUENTA_INACTIVA`; junto con `finalizada_en` |
| `finalizada_por_id` | FK `usuarios.id` | Quien revocó; `NULL` si venció |

Índices únicos parciales `WHERE finalizada_en IS NULL` sobre `delegado_id` y sobre `delegante_id`. Además, `usuarios.delegacion_vence_en` (`timestamptz`, `NULL` salvo en un delegado): copia de `vence_en` para que `deps.py` lo compare sin otra consulta (NFR-29). `CHECK (delegacion_vence_en IS NULL OR rol = 'SUPERADMIN')`.

### 6.3 Endpoints (`/api/v1/users/delegaciones`)

| Método y ruta | Quién | Qué hace |
| --- | --- | --- |
| `POST /` | `SUPERADMIN` titular | `{delegado_id, vence_en, motivo?}` → `201` |
| `POST /{id}/revocacion` | `SUPERADMIN` titular | Termina la delegación (`REVOCADA`) → `200` |
| `GET /` | `SUPERADMIN` | Activas y pasadas, con nombre y apellido de las partes (`datos_publicos_por_ids`) |
| `GET /me` (en `/auth/me`) | Todos | `/auth/me` suma `delegacion: {vence_en, delegante} \| null` para el aviso del frontend |

### 6.4 Frontend

- Gestión de usuarios (titular): "Delegar mi rol" en la ficha de un Administrador Local, con fecha de fin (atajos: 1 día, 1 semana, fecha) y motivo; lista de delegaciones con "Revocar".
- Delegado: una franja fija "Tenés el rol de Superadministrador delegado por {delegante} hasta el {fecha}". Al vencer, el próximo pedido responde `401 TOKEN_REVOCADO` y vuelve al login, como cualquier revocación.

---

## 7. Códigos de error nuevos

| HTTP | `code` | Cuándo |
| --- | --- | --- |
| `409` | `SIN_FALTA_VIGENTE` | Suspensión decidida sin falta vigente (RN-103) |
| `409` | `LLAMADO_NO_ANULABLE` | El llamado ya está anulado o forma parte de una falta (RN-106) |
| `404` | `FALTA_NO_ENCONTRADA` | La falta no existe o es de otro usuario (RN-138) |
| `409` | `FALTA_NO_ANULABLE` | La falta ya está anulada, se usó en una suspensión, la formaron llamados o es de un año anterior: sólo se anula una falta directa vigente (RN-138, RN-102) |
| `422` | `DELEGADO_INVALIDO` | El delegado no es `ADMIN_LOCAL` `ACTIVO` o ya tiene una delegación (RN-112) |
| `409` | `DELEGACION_ACTIVA` | El titular ya delegó, o se intenta cambiar rol o sede de un delegado (RN-112, RN-118) |
| `422` | `DURACION_INVALIDA` | `vence_en` pasada o más allá de `delegacion.max_dias` (RN-115) |
| `404` | `DELEGACION_NO_ENCONTRADA` | La delegación no existe o ya terminó |

Se reutilizan `USUARIO_NO_ENCONTRADO`, `PERMISO_INSUFICIENTE`, `TOKEN_REVOCADO`, `ULTIMO_SUPERADMIN` y `CUENTA_SUSPENDIDA`.

---

## 8. Criterios de aceptación

### 8.1 Fase A — `tests/users/test_sanciones.py`

| ID | Criterio | Cubre |
| --- | --- | --- |
| AC-138 | Un `ADMIN_LOCAL` registra un llamado a un estudiante de su sede: `201`, el llamado queda pendiente y el estudiante recibe una notificación `LLAMADO_ATENCION` | RN-100, RN-110 |
| AC-139 | Sin motivo o con motivo en blanco: `422` | RN-100 |
| AC-140 | A un estudiante o docente de otra sede, o a un administrador: `404` | RN-100, P6 |
| AC-141 | El 3.º llamado pendiente crea una falta, asocia los tres llamados y deja el contador en 0; con el parámetro en 2, lo hace el 2.º | RN-101, RN-108 |
| AC-142 | Con una falta vigente, `POST …/sanciones/suspender` deja la cuenta `SUSPENDIDO` hasta `ahora + dias_suspension`, revoca sus tokens (`401 TOKEN_REVOCADO`) y notifica `SANCION_SUSPENSION` | RN-103 |
| AC-143 | Sin falta vigente: `409 SIN_FALTA_VIGENTE` | RN-103 |
| AC-144 | La falta que completa `faltas_para_suspension` suspende en la misma transacción, marca las faltas como usadas y registra el historial con `origen = 'USR-09'` | RN-104 |
| AC-145 | Dos llamados simultáneos sobre el mismo estudiante con 2 pendientes crean exactamente una falta | RN-109 |
| AC-146 | Anular un llamado pendiente guarda quién y por qué y no cuenta para la falta; anular uno que forma parte de una falta: `409 LLAMADO_NO_ANULABLE` | RN-106 |
| AC-147 | Levantar la suspensión con `PATCH /estado` conserva llamados, faltas e historial | RN-105, RN-111 |
| AC-148 | `procesar-sanciones` activa las suspensiones vencidas y es idempotente | RN-105 |
| AC-149 | Semáforo: verde sin pendientes; amarillo con un llamado pendiente o una falta vigente; rojo suspendido | RN-107 |
| AC-150 | Un docente pide semáforos de alumnos de su sede y de otra: recibe sólo los de su sede, sin motivos ni cantidades | RN-107, P6 |
| AC-151 | `GET /me/disciplina` devuelve el propio historial sin datos del administrador | P6 |
| AC-152 | `registrar_llamado_de_atencion` no hace `commit`: si el llamador hace `rollback`, no queda ni el llamado, ni la falta, ni la notificación | §5.4, SPEC-06 RN-N10 |
| AC-153 | Una falta creada el 31/12 a las 23:59 (hora del laboratorio) no cuenta el 01/01 a las 00:00 para la suspensión automática, la decidida ni el semáforo; una del 01/01 del mismo año cuenta en diciembre | RN-102 |
| AC-154 | Migración `0024`: upgrade → downgrade → upgrade y esquema igual a los modelos (`tests/test_migraciones.py`) | §5.2 |
| AC-191 | `POST /users/{id}/faltas` crea una falta vigente sin tocar los llamados pendientes y notifica `SANCION_FALTA`; sin motivo, `422`; fuera de jurisdicción o a un administrador, `404` | RN-137 |
| AC-192 | Con una falta vigente (por llamados o directa), una falta directa suspende la cuenta en la misma transacción | RN-104, RN-137 |
| AC-193 | Una falta directa y el llamado que completa otra, simultáneos, producen dos faltas y una sola suspensión | RN-109 |
| AC-194 | Anular una falta directa vigente guarda quién y por qué y deja de contar; una usada, anulada o formada por llamados: `409 FALTA_NO_ANULABLE` | RN-138 |
| AC-195 | `registrar_falta_directa` no hace `commit`: con `rollback` no queda la falta, la suspensión ni el aviso | §5.4 |
| AC-196 | El historial muestra las faltas de años anteriores con `vigente: false` y el motivo de las directas; `GET /me/disciplina` no expone quién las registró | RN-102, P6 |
| AC-209 | Las sanciones valen igual para un docente de la sede: tres llamados y una rotura suspenden su cuenta con los mismos avisos; se le puede suspender con una falta vigente y anular una falta directa; el semáforo aparece en su ficha y en el directorio, y él ve su historial en `GET /me/disciplina` | RN-100, RN-107, RN-137 |
| AC-210 | Un docente pide los semáforos de un estudiante, de otro docente y el propio, los tres de su sede: recibe sólo el del estudiante. Un administrador local recibe los tres | RN-107, P6 |

### 8.2 Fase B — `tests/users/test_delegacion.py`

| ID | Criterio | Cubre |
| --- | --- | --- |
| AC-155 | Un titular delega en un `ADMIN_LOCAL`: el delegado queda `SUPERADMIN` sin sede, sus tokens anteriores dan `401` y, tras iniciar sesión, ve ambas sedes en `inventory`, `loans` y `spaces` | RN-113 |
| AC-156 | Delegar en un estudiante, docente, `SUPERADMIN` o cuenta no activa: `422 DELEGADO_INVALIDO` | RN-112 |
| AC-157 | `vence_en` pasada o mayor que `delegacion.max_dias`: `422 DURACION_INVALIDA` | RN-115 |
| AC-158 | Al vencer, el primer pedido del delegado responde `401 TOKEN_REVOCADO` y la cuenta vuelve a `ADMIN_LOCAL` con su sede original | RN-114 a |
| AC-159 | `procesar-sanciones` y el login vencen la delegación igual, una sola vez | RN-114 b y c |
| AC-160 | El titular revoca: el delegado vuelve a su sede y la delegación queda `REVOCADA` con quién la revocó | RN-117 |
| AC-161 | El delegado no puede delegar, revocar, nombrar `SUPERADMIN` (por edición o con el alta directa), editar el correo, la contraseña o los datos de otro `SUPERADMIN` ni suspender a un titular: `403` | RN-116 |
| AC-162 | Desactivar al último titular responde `409 ULTIMO_SUPERADMIN` aunque haya un delegado | RN-118 |
| AC-163 | Suspender al delegado termina la delegación (`CUENTA_INACTIVA`) y restaura rol y sede | RN-114, RN-118 |
| AC-164 | Dos delegaciones simultáneas al mismo delegado o del mismo titular: una sola prospera; la otra, `409` | RN-112 |
| AC-165 | `/auth/me` del delegado incluye `delegacion.vence_en` | §6.3 |

### 8.3 Frontend (`npm run typecheck`, `npm run build`, Vitest y recorrido manual)

| ID | Criterio |
| --- | --- |
| AC-166 | Registrar un llamado desde la ficha muestra el aviso de falta o de suspensión cuando corresponde |
| AC-167 | El directorio y la ficha muestran el semáforo; "Suspender" sólo aparece con falta vigente |
| AC-197 | "Registrar rotura o pérdida" avisa que es una falta directa y muestra la suspensión si la hubo |
| AC-168 | El delegado ve la franja con la fecha de fin; al vencer, vuelve al login |

---

## 9. Casos de borde

| ID | Caso | Resultado |
| --- | --- | --- |
| EC-67 | Llamado a un estudiante ya suspendido | Se registra; si forma falta, la falta se crea pero la suspensión no se extiende (D-05) |
| EC-68 | Se baja `llamados_por_falta` de 3 a 2 con un estudiante que tiene 2 pendientes | No se crea la falta hasta el próximo llamado (RN-108) |
| EC-69 | El administrador levanta una suspensión automática | Las faltas siguen marcadas como usadas; el contador de faltas arranca de cero (Q-04) |
| EC-70 | `loans` registra un llamado de un usuario que ahora es administrador, o de una cuenta dada de baja | `registrar_llamado_de_atencion` lanza `ValueError` antes de escribir nada: es un error del llamador |
| EC-71 | El delegado tiene una pestaña abierta cuando vence | El próximo pedido da `401 TOKEN_REVOCADO` y la pestaña vuelve al login |
| EC-72 | El titular se va de vacaciones y lo desactivan | La delegación sigue hasta `vence_en` (RN-119) |
| EC-73 | Un delegado intenta editar `delegacion.max_dias` | `403` (RN-116) |
| EC-81 | Un estudiante suspendido en diciembre por 30 días | La suspensión sigue hasta `suspendido_hasta`: el cambio de año reinicia las faltas, no las suspensiones |
| EC-82 | Dos llamados pendientes de diciembre y uno en enero | Forman una falta del año nuevo (Q-09, valor por defecto) |
| EC-83 | Falta directa a una cuenta ya suspendida | Se registra y queda vigente, sin extender la suspensión (D-05) |
| EC-74 | Cambia el reloj o la zona horaria del servidor | `vence_en` y `suspendido_hasta` son `timestamptz` y se comparan con `now()` de PostgreSQL o `datetime.now(UTC)` |

---

## 10. Requisitos no funcionales

| ID | Requisito |
| --- | --- |
| NFR-29 | El chequeo de vencimiento de la delegación en `deps.py` no agrega consultas: compara `usuarios.delegacion_vence_en`, que ya viene en la fila cargada |
| NFR-30 | Cobertura ≥ 90 % de las líneas nuevas de `users` (P7) |
| NFR-31 | Las invariantes viven en PostgreSQL: `CHECK` de coherencia, índices únicos parciales y `ON DELETE RESTRICT` (P5) |
| NFR-32 | Ningún aviso ni respuesta a terceros incluye DNI, correo, teléfono ni motivos (P6) |

---

## 11. Preguntas y decisiones

### 11.1 Preguntas para la referente (correo D6)

| ID | Pregunta | Respuesta o valor por defecto | Origen |
| --- | --- | --- | --- |
| Q-01 | Al convertirse tres llamados en falta, ¿el contador de llamados vuelve a cero? | Sí (RN-101) | `MEMORY.md` §6, pregunta 2 |
| Q-02 | ¿Las faltas vencen (por ejemplo, por cuatrimestre)? | **Respondida:** no vencen; se reinician con el año calendario (RN-102) | Pregunta 2 |
| Q-03 | ¿Cuántos días dura la suspensión por defecto? | **Respondida:** 1 mes. **Falta precisar** si son 30 días o un mes calendario; por defecto, 30 días | Pregunta 2 |
| Q-04 | Tras una suspensión automática, ¿las faltas que la causaron dejan de contar? | Sí (RN-104) | Nueva |
| Q-05 | ¿El no retiro cuenta como llamado, igual que la devolución demorada? | **Respondida:** sí, los dos son llamado de atención (CS-03) | C20 y pregunta 7 de SPEC-05 §15.2 |
| Q-06 | ¿Las sanciones valen también para docentes? | **Respondida** (22/12/2026, por WhatsApp: "Sanciones para ambos"): sí, estudiantes y docentes (RN-100, RN-107, v1.2.0) | Nueva |
| Q-09 | Con el año nuevo, ¿se reinician también los llamados pendientes? | No: la respuesta sólo habló de faltas (EC-82) | Q-02 |
| Q-10 | ¿Quién registra la rotura o la pérdida? | El administrador de la sede o el Superadministrador, como los llamados | Respuesta sobre roturas |
| Q-11 | ¿Un docente puede ver el semáforo de otro docente? | No: sólo el de los estudiantes de su sede (RN-107), que es lo más restrictivo (P6) | Q-06 |

### 11.2 Preguntas para el equipo

| ID | Pregunta | Propuesta |
| --- | --- | --- |
| Q-07 | ¿Cuántos días puede durar como máximo una delegación? | **Resuelta:** 90, por la respuesta de la referente (el equipo había propuesto 60 el 2026-12-01); configurable en `delegacion.max_dias` |
| Q-08 | ¿Los umbrales del semáforo (RN-107) son los correctos? ¿Amarillo desde el primer llamado o recién con una falta? | **Resuelta el 2026-12-01:** amarillo desde el primer llamado pendiente |

### 11.3 Decisiones

> **Resueltas el 2026-12-01:** el Perfil 1 adoptó todas las recomendaciones (columna "Recomendación"; ADR-030).

| ID | Pregunta | Opciones | Recomendación |
| --- | --- | --- | --- |
| D-01 | ¿Un spec o dos? | (a) Uno con dos fases · (b) Uno por requisito | **(a)**: comparten migración, CLI y revisión de seguridad de `users`, y la planificación los pide juntos (sprint 1, P1). Las fases van en PRs separados |
| D-02 | ¿Dónde se guarda la suspensión por sanción? | (a) Estados existentes + `origen` en el historial · (b) Tabla `suspensiones` | **(a)**: el login, la revocación y el fin automático ya funcionan y están probados (SPEC-01 AC-18) |
| D-03 | ¿`orden_id` con FK a `loans`? | (a) Sin FK · (b) FK a `ordenes` | **(a)**: `users` no depende del esquema de `loans` (como `notificaciones.referencia_id`) |
| D-04 | ¿Cómo registra `loans` un llamado? (C20) | (a) Función pública sin `commit` · (b) Evento | **(a)**, como propuso el Perfil 3 |
| D-05 | Llamado que forma falta con la cuenta ya suspendida | (a) No extiende · (b) Extiende la suspensión | **(a)**: más predecible; el administrador puede volver a suspender al levantar |
| D-06 | ¿Se anula un llamado que ya forma parte de una falta? | (a) No · (b) Sí, deshaciendo la falta | **(a)**: deshacer en cascada (falta, quizás suspensión) es frágil; el administrador levanta la suspensión |
| D-07 | ¿Qué ve el docente? | (a) Sólo el color · (b) Color y cantidad de faltas | **(a)**: USR-09 pide un indicador; P6 |
| D-08 | ¿Cómo se aplica la delegación? | (a) Materializada: cambiar `rol` y `sede` y guardar la original · (b) Rol efectivo calculado en `deps.py` sin tocar la fila | **(a)**: `resolver_alcance_sede`, `puede_ver_sede`, `sede_para_alta`, `require_roles` y los módulos de otros perfiles leen `usuario.rol`; con (b) habría que cambiarlos todos o arriesgar que el ORM persista un rol cambiado en memoria |
| D-09 | ¿Cuántas delegaciones activas? | (a) Una por titular y una por delegado · (b) Varias | **(a)**: es lo que pide GLO-01 (vacaciones de un titular) |
| D-10 | ¿Se puede extender una delegación? | (a) No: revocar y volver a delegar · (b) `PATCH vence_en` | **(a)**: menos superficie; el caso es raro |
| D-11 | ¿El delegado puede renunciar? | (a) No: lo revoca un titular · (b) Sí | **(a)**: evita que un delegado deje sin Superadministrador presente a la sede |
| D-12 | ¿Una migración o dos? | (a) `0024` para la Fase A y `0025` para la B · (b) Todo en `0024` | **(a)** (la de la Fase B quedó en `0026`: la `0025` la tomó SPEC-06 Fase C): cada fase con su PR y su migración reversible; `down_revision` se fija al abrir cada PR |
| D-13 | ¿Revocar sesiones al empezar y al terminar la delegación? | (a) Sí, `token_version + 1` · (b) No | **(a)**: el frontend recarga permisos y menús desde cero; el costo es volver a iniciar sesión dos veces |
| D-14 | ¿Cómo se expresa el reinicio anual? | (a) Regla fija de año calendario, sin parámetro · (b) Mantener `vigencia_faltas_dias` y sumar un parámetro de modo | **(a)**: es la única regla que pidió la referente y un parámetro en días la contradice |
| D-15 | ¿Dónde se guarda la falta directa? | (a) En `faltas`, con `motivo` · (b) Como tres llamados automáticos · (c) Tabla propia | **(a)**: cuenta igual que las otras para RN-104; (b) falsea el historial |
| D-16 | ¿Se anula una falta directa? | (a) Sí, mientras no se usó en una suspensión · (b) No | **(a)**: un error de carga dejaría al estudiante a un paso de la suspensión todo el año |

---

## 12. Coordinación

| ID | Para | Pedido | Bloquea |
| --- | --- | --- | --- |
| CS-01 | Perfil 5 (`notifications`) | Agregar `LLAMADO_ATENCION`, `SANCION_FALTA` y `SANCION_SUSPENSION` (o un único `SANCION`, a decidir) con sus plantillas y claves de §5.6, más `DELEGACION_INICIADA` y `DELEGACION_FINALIZADA` (`NORMAL`, claves `vence_en`) si se aceptan. Responde §6.4 de SPEC-06 | El merge de la Fase A (los tipos tienen que existir) |
| CS-02 | Perfil 5 (`notifications`) | Fase C de SPEC-06 (`por_correo`, `enviar-correos`): los avisos de sanciones son el primer uso con un destinatario que no puede entrar | Que USR-09 quede completo |
| CS-03 | Perfil 3 (`loans`) | Responde C20 con D-04: llamar a `registrar_llamado_de_atencion(db, usuario_id, motivo=…, orden_id=…, registrado_por_id=…)` al registrar una devolución demorada (RN-L21) y un no retiro (RN-L23), confirmados en Q-05. Tres cuidados: (1) el no retiro automático (PRE-08) todavía no existe en `loans`, así que ese llamado llega con esa fase; (2) la función vale para estudiantes y docentes (v1.2.0), pero lanza `ValueError` si la cuenta es de un administrador o no está activa ni suspendida (EC-70): `loans` no la llama en ese caso, si no la devolución fallaría; (3) se propone un llamado por orden y por causa, no por línea, para que devolver tarde tres equipos de un mismo pedido no sea una falta. Una demora o un no retiro causados por un cierre del laboratorio no cuentan (SPEC-15 RN-146). Rotura o pérdida al recibir el equipo: `registrar_falta_directa` o `POST /users/{id}/faltas`. En "Gestión de Entregas", el botón "Registrar llamado" puede llamar directo a `POST /users/{id}/llamados` | No bloquea la Fase A |
| CS-04 | Perfil 3 (`loans`, PRE-20) | Mostrar el semáforo en el panel docente con `GET /users/disciplina/semaforos` o `semaforos_por_ids` | No bloquea |
| CS-05 | Perfil 1 (despliegue, SPEC-11 X1) | Línea de `procesar-sanciones` en `deploy/crontab` | Fase A en producción |
| CS-06 | Todos | Informativo: durante una delegación, un `ADMIN_LOCAL` es `SUPERADMIN` en la base; ningún módulo tiene que hacer nada. Si alguno guarda el rol o la sede del actor en sus propias tablas, que lo avise | — |

---

## 13. Trazabilidad

| Requisito | Reglas | Endpoints o funciones | Tests |
| --- | --- | --- | --- |
| USR-09 | RN-100…RN-111, RN-137, RN-138 | `POST /users/{id}/llamados`, `…/anulacion`, `…/sanciones/suspender`, `GET …/disciplina`, `GET /me/disciplina`, `GET /disciplina/semaforos`, `registrar_llamado_de_atencion`, `POST /users/{id}/faltas`, `…/faltas/{id}/anulacion`, `registrar_falta_directa`, `procesar-sanciones` | AC-138…AC-154, AC-166, AC-167, AC-191…AC-197, AC-209, AC-210 |
| GLO-01 (delegación) | RN-112…RN-119 | `POST /users/delegaciones`, `…/revocacion`, `GET /users/delegaciones`, `/auth/me`, `deps.py` | AC-155…AC-165, AC-168 |
| GLO-03 | RN-108 | Claves `sanciones.*` y `delegacion.max_dias` | AC-141, AC-157 |

---

## 14. Historial de cambios

| Versión | Fecha | Autor | Cambio |
| --- | --- | --- | --- |
| 1.2.0 | 2026-12-28 | Perfil 1 (con asistencia de IA) | Respuesta de la referente a Q-06: las sanciones alcanzan también a los docentes (RN-100, RN-107, RN-137, AC-140, AC-191, EC-70, CS-03; AC-209 y AC-210 nuevos). Q-11 nueva, con el valor más restrictivo. Sin cambios de modelo, migración ni parámetros |
| 1.1.1 | 2026-12-22 | Perfil 1 (con asistencia de IA) | Editorial, sin cambio de contrato: §7 aclara que `FALTA_NO_ANULABLE` cubre también una falta directa de un año anterior, porque RN-138 sólo permite anular una vigente |
| 1.1.0 | 2026-12-22 | Perfil 1 (con asistencia de IA) | **Aprobado.** Respuestas de la referente: las faltas se reinician con el año calendario (RN-102, AC-153; se quita `sanciones.vigencia_faltas_dias`), falta directa por rotura o pérdida (RN-137, RN-138, D-15, D-16), suspensión de 30 días, delegación de hasta 90 y no retiro y demora como llamados (CS-03). Q-09 y Q-10 nuevas; Q-03 y Q-06 a precisar |
| 1.0.2 | 2026-12-15 | Perfil 1 (con asistencia de IA) | RN-116 y AC-161: el delegado tampoco edita los datos de otra cuenta `SUPERADMIN` ni crea cuentas `SUPERADMIN`. Sin esto podía cambiar el correo o la contraseña de un titular, o darse de alta otra cuenta, y conservar el rol al terminar la delegación (revisión del backend PR #59) |
| 1.0.1 | 2026-12-12 | Perfil 1 (con asistencia de IA) | Editorial, sin cambio de contrato: la migración de la Fase B pasa a `0026_users_delegacion`, porque `0025_notifications_correo` (SPEC-06 Fase C, backend PR #56) entró antes a `develop` |
| 1.0.0 | 2026-12-01 | Perfil 1 | **Aprobado** con las recomendaciones de §11.3 (D-01…D-13) y las propuestas de Q-07 (60 días) y Q-08 (amarillo desde el primer llamado). ADR-030. Q-01…Q-06 siguen esperando a la referente con sus valores por defecto. Plan y tareas aprobados el mismo día |
| 0.1.0 | 2026-12-01 | Perfil 1 (con asistencia de IA) | Borrador inicial a partir de ADR-022 (d, e, f y g), USR-09 y GLO-01 del ERS, C20 de SPEC-05, D-10 de SPEC-09 y §6 de SPEC-06. Preguntas Q-01…Q-06 para la referente (correo D6) |
