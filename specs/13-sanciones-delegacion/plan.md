# PLAN-13 — Plan técnico de implementación de SPEC-13

| Campo | Valor |
| --- | --- |
| **Spec** | `specs/13-sanciones-delegacion/spec.md` (v1.2.0; la v1.1.0, `APROBADO` el 2026-12-22; la v1.0.0 se aprobó el 2026-12-01, ADR-030) |
| **Estado del plan** | `APROBADO` — v1.0.0, 2026-12-01 por el Perfil 1. La v1.1.0 (2026-12-22) traslada los cambios del spec v1.1.0, ya aprobado; pendiente de revisión del Perfil 1 junto con el código |
| **Perfil** | 1 |
| **Entrega** | Fase A (sanciones, USR-09) y Fase B (delegación, GLO-01), cada una con un PR de backend y uno de frontend (D-01, D-12). La B no depende de la A, salvo por la CLI `procesar-sanciones`, que crea la A |

---

## 1. Punto de partida (`develop` al 2026-12-01: backend `e195464`, frontend `23c320c`)

| Elemento | Situación | Impacto en el plan |
| --- | --- | --- |
| `users/models.py` | `Usuario` con `estado`, `suspendido_hasta` (`CHECK suspension_coherente`), `token_version`, `rol` y `sede` (`CHECK ck_usuarios_sede_segun_rol`); `UsuarioHistorialEstado` y `UsuarioHistorialCambios` | Modelos nuevos `LlamadoAtencion`, `Falta` (A) y `DelegacionSuperadmin` (B) en el mismo archivo; columnas nuevas `usuarios_historial_estado.origen` (A) y `usuarios.delegacion_vence_en` (B). `alembic/env.py` ya importa el módulo |
| `users/service.py` | `TRANSICIONES` (`:58`), `_registrar_historial` (`:129`), `autenticar` (`:220`, fin automático de la suspensión), `_bloquear` (`:265`, `FOR UPDATE`), `_en_jurisdiccion` (`:340`), `cambiar_estado` (`:382`, `ULTIMO_SUPERADMIN` en `:429`), `editar_por_admin` (`:524`, `ULTIMO_SUPERADMIN` en `:577`) | Ya tiene casi todo: la suspensión reutiliza `TRANSICIONES` y `_registrar_historial` (D-02). El servicio crece mucho: lo nuevo va en `users/sanciones.py` y `users/delegacion.py`, y `service.py` sólo reexporta la interfaz pública (§4.3) |
| `users/router.py` | `auth_router` (`/auth`) y `users_router` (`/users`); `/{usuario_id}` captura cualquier segmento | Las rutas fijas nuevas (`/disciplina/semaforos`, `/delegaciones`) se registran **antes** de `/{usuario_id}` |
| `users/cli.py` | `argparse` con un único subcomando (`crear-superadmin`) | Se suma `procesar-sanciones` (§4.4) |
| `core/deps.py` | `_sesion_autenticada` (`:40`) carga el usuario y responde `401 TOKEN_REVOCADO` si cambió `token_version` o el estado | Ahí va el vencimiento de la delegación (§5.3); sin consultas nuevas (NFR-29) |
| `config/service.py` | `obtener_parametro(db, clave)` (`:107`) con tipo y rango | Lectura de `sanciones.*` y `delegacion.max_dias`. Las claves se siembran en las migraciones, como `0005` |
| `notifications` | `crear_notificacion` en `develop` (backend PR #54); no existen `LLAMADO_ATENCION`, `SANCION_*` ni `por_correo` | Bloqueo de la Fase A hasta CS-01 (§7). `por_correo` (CS-02) se suma cuando exista, sin cambiar este plan |
| Migraciones | Cabeza `0022_loans_ciclo_entrega`; `0023` reservada para SPEC-12 Fase B | `0024_users_sanciones` (A) y `0026_users_delegacion` (B; la `0025` la tomó SPEC-06 Fase C), con `down_revision` igual a la cabeza de `develop` al abrir cada PR. `tests/test_migraciones.py` las cubre sin test propio |
| `deploy/crontab` | Copia de seguridad (02:00) y limpieza de archivos (03:00) | Línea de `procesar-sanciones` cada 5 minutos, con su latido (CS-05) |
| Tests de backend | `tests/conftest.py` con `crear_usuario` (`:164`) y `auth` (`:204`); `tests/users/` con un archivo por tema | `tests/users/test_sanciones.py` y `tests/users/test_delegacion.py` |
| Frontend | `features/users/{pages,services,types,components}` (`UsersPage.tsx`, `ProfilePage.tsx`, `usersApi.ts`); `features/auth/{AuthContext.tsx,types.ts,roles.ts}`; `components/layout/MainLayout.tsx` | Componentes nuevos en `features/users/components`; la lógica que se prueba va en módulos puros con su test (como `telefono.ts`) |

---

## 2. Ramas y orden de entrega

| PR | Rama | Base | Contenido | Depende de |
| --- | --- | --- | --- | --- |
| 1 | backend `feat/sanciones` | `develop` | Fase A completa, migración `0024`, CLI y `crontab` | CS-01 mergeado para poder mergear (los tests usan los tipos nuevos) |
| 2 | frontend `feat/sanciones` | `develop` | Ficha, directorio, perfil propio | PR 1 |
| 3 | backend `feat/delegacion` | `develop` | Fase B completa, migración `0026`, `deps.py` | PR 1 (la CLI) |
| 4 | frontend `feat/delegacion` | `develop` | Delegar, revocar, franja del delegado | PR 3 |

Si CS-01 se demora, se invierte el orden: la Fase B no necesita tipos nuevos (los avisos de delegación son opcionales) y en ese caso crea ella la CLI con el subcomando sólo para delegaciones.

---

## 3. Dependencias nuevas

Ninguna, ni en el backend ni en el frontend.

---

## 4. Fase A — Sanciones (backend `feat/sanciones`)

### 4.1 Modelo y migración `0024_users_sanciones`

- `LlamadoAtencion` y `Falta` según spec §5.2, con `ON DELETE RESTRICT` hacia `usuarios` y los `CHECK` de coherencia (anulación completa o vacía; anulado ⇒ sin falta; motivo no vacío).
- **v1.1.0:** `Falta` suma `motivo` (`NULL` si la formaron llamados; con motivo es una falta directa), `orden_id` (sin FK), `registrado_por_id`, `anulada_en`, `anulada_por_id` y `motivo_anulacion`, con tres `CHECK`: motivo `NULL` o no vacío; anulación completa o vacía; anulada ⇒ directa y sin usar. Se edita la `0024`, que no está en `develop`: una base que ya la aplicó baja a la `0023` y vuelve a subir (con la Fase B aplicada, baja también la `0026`).
- `UsuarioHistorialEstado.origen: Mapped[str | None]` (`varchar(20)`, `CHECK (origen IS NULL OR origen = 'USR-09')`).
- Índices: `llamados_atencion (usuario_id) WHERE falta_id IS NULL AND anulado_en IS NULL` (pendientes) y `faltas (usuario_id) WHERE usada_en_suspension_en IS NULL AND anulada_en IS NULL` (candidatas a vigentes: el año se filtra al leer).
- Siembra de `sanciones.llamados_por_falta` (3), `sanciones.faltas_para_suspension` (2) y `sanciones.dias_suspension` (30) con tipo `ENTERO`, rango, unidad y descripción (spec §4). La v1.1.0 quita `sanciones.vigencia_faltas_dias` de la migración, de `config/seed.py` y del código (D-14). `downgrade` borra claves, índices, tablas y columna.

### 4.2 Servicio `users/sanciones.py`

| Función | Qué hace | Reglas |
| --- | --- | --- |
| `registrar_llamado_de_atencion(db, usuario_id, *, motivo, orden_id, registrado_por_id)` | Pública (C20). `_bloquear` al usuario; valida que sea `ESTUDIANTE` o `DOCENTE` (si no, `ValueError`, EC-70); inserta; si los pendientes llegan al parámetro, crea la falta, la asocia y, si las vigentes llegan al otro parámetro y la cuenta está `ACTIVO`, suspende (RN-104). Llama a `crear_notificacion` por cada evento. Sin `commit` | RN-101, RN-102, RN-104, RN-109, RN-110 |
| `registrar_falta_directa(db, usuario_id, *, motivo, orden_id, registrado_por_id)` | Pública (v1.1.0), con el contrato de la anterior: sin `commit`, sin validar jurisdicción, `ValueError` si no es un estudiante o docente sancionable. Devuelve `ResultadoFalta`. No toca los llamados pendientes | RN-137, RN-104, RN-109, RN-110 |
| `_crear_falta(db, usuario, falta, *, actor_id, umbrales, ahora)` | Común a RN-101 y RN-137: inserta la falta, avisa `SANCION_FALTA` y, si las vigentes llegan al umbral con la cuenta `ACTIVO`, las marca usadas y suspende | RN-104 |
| `registrar_falta(db, actor, usuario_id, datos)` | Endpoint: jurisdicción, `registrar_falta_directa` y confirma | RN-137 |
| `anular_falta(db, actor, usuario_id, falta_id, motivo)` | Bloquea, valida (directa y vigente) y marca la anulación; `404 FALTA_NO_ENCONTRADA`, `409 FALTA_NO_ANULABLE` | RN-138 |
| `registrar_llamado(db, actor, usuario_id, datos)` | Endpoint: valida jurisdicción con `_en_jurisdiccion` (fuera, `404`), llama a la anterior con `registrado_por_id=actor.id` y confirma | RN-100 |
| `anular_llamado(db, actor, usuario_id, llamado_id, motivo)` | Bloquea, valida y marca la anulación | RN-106 |
| `suspender_por_sancion(db, actor, usuario_id, motivo)` | Bloquea; exige falta vigente; usa `_suspender` | RN-103 |
| `_suspender(db, usuario, *, motivo, actor_id)` | Común a RN-103 y RN-104: `estado = SUSPENDIDO`, `suspendido_hasta = ahora + dias`, `token_version + 1`, historial con `origen = 'USR-09'`, aviso `SANCION_SUSPENSION` | RN-103, RN-104 |
| `historial_disciplinario(db, usuario)` y `semaforo(...)` | Lecturas para la ficha y el perfil propio | RN-107, P6 |
| `semaforos_por_ids(db, ids)` | Pública: una consulta agregada por estado, pendientes y faltas vigentes | RN-107 |
| `procesar_vencimientos_de_suspension(db, ahora)` | Igual que el bloque de `autenticar`, para todas las vencidas, con `FOR UPDATE SKIP LOCKED` | RN-105 |

`service.py` reexporta `registrar_llamado_de_atencion`, `registrar_falta_directa` y `semaforos_por_ids` para que los otros módulos importen siempre de `users.service` (como `datos_publicos_por_ids`). La vigencia de una falta (RN-102) se calcula al leer, sin guardar un estado que haya que actualizar: sin usar, sin anular y con `creada_en` dentro del año calendario de `ahora` en `ZONA_HORARIA_LAB` (`_anio_lab(ahora)` da los dos extremos y lo usan la consulta y la vista del historial). La falta se guarda con `creada_en = ahora`, el mismo instante con el que se cuenta, y no con el `now()` de la base, que es el inicio de la transacción: si no, una que cruza la medianoche del 31/12 contaría distinto al crearse y al leerse. `_ahora()` es el único reloj del módulo, para que los tests lo fijen.

### 4.3 Esquemas y router

- `schemas.py`: `LlamadoCreate`, `FaltaCreate`, `AnulacionLlamado`, `SuspensionSancion` (con `_INPUT_CONFIG`), `LlamadoResponse`, `FaltaPropia` (motivo, orden y anulación, sin quién; P6), `FaltaResponse` (suma `registrado_por_id` y `anulada_por_id`), `ResultadoFaltaResponse`, `SuspensionResponse`, `DisciplinaResponse`, `ResultadoLlamadoResponse` y `Semaforo = Literal["verde", "amarillo", "rojo"]`. `UsuarioDetalle` y `UsuarioResumen` suman `estado_disciplinario: Semaforo | None` (`None` para quien no es estudiante).
- `router.py` (prefijo `/users`): `GET /me/disciplina`, `GET /disciplina/semaforos` (`ids` con tope de 100, el mismo `le=100` del `limit` del directorio), `POST /{usuario_id}/llamados`, `PATCH /{usuario_id}/llamados/{llamado_id}/anulacion`, `POST /{usuario_id}/faltas`, `PATCH /{usuario_id}/faltas/{falta_id}/anulacion`, `POST /{usuario_id}/sanciones/suspender`, `GET /{usuario_id}/disciplina`. Errores nuevos con `AppError` (spec §7).
- El directorio calcula el semáforo de la página con `semaforos_por_ids` (una consulta más por página, no una por usuario).

### 4.4 CLI y despliegue

- `python -m app.modules.users.cli procesar-sanciones`: abre su sesión, corre `procesar_vencimientos_de_suspension` (y, desde la Fase B, `procesar_vencimientos_de_delegacion`), confirma e imprime cuántas procesó. Código de salida distinto de 0 si falla, para el latido.
- `deploy/crontab`: `*/5 * * * * python -m app.modules.users.cli procesar-sanciones && /app/deploy/latido.sh MONITOREO_PING_SANCIONES`; la variable nueva en `deploy/.env.prod.example` y en `docs/operacion.md`.

### 4.5 Tests (`tests/users/test_sanciones.py`)

AC-138…AC-153, AC-191…AC-196 y EC-81…EC-83, anotados con `# AC-NN`. El cambio de año (AC-153, EC-81, EC-82) se prueba fijando `sanciones._ahora`. La concurrencia (AC-145, AC-193) con dos sesiones y `asyncio.gather`, como `tests/inventory/test_gestion.py` y `tests/config/test_sedes.py`. AC-152 y AC-195 llaman a la función pública dentro de una transacción y hace `rollback`. AC-154 lo cubre `tests/test_migraciones.py`. Las notificaciones se verifican leyendo la tabla `notificaciones`, sin importar nada privado de `notifications`.

## 5. Fase B — Delegación (backend `feat/delegacion`)

### 5.1 Modelo y migración `0026_users_delegacion`

- `DelegacionSuperadmin` según spec §6.2, con índices únicos parciales `WHERE finalizada_en IS NULL` sobre `delegado_id` y `delegante_id`, y `CHECK` de coherencia de `finalizada_en`, `motivo_fin` y `finalizada_por_id`.
- `usuarios.delegacion_vence_en` con `CHECK (delegacion_vence_en IS NULL OR rol = 'SUPERADMIN')`.
- Siembra de `delegacion.max_dias` (90 desde la v1.1.0; antes, 60).

### 5.2 Servicio `users/delegacion.py`

| Función | Qué hace | Reglas |
| --- | --- | --- |
| `es_titular(usuario)` | `rol == SUPERADMIN and delegacion_vence_en is None` | RN-112, RN-116 |
| `delegar(db, actor, datos)` | Bloquea **en orden de id** al actor y al delegado (evita deadlocks); valida; inserta; `rol`, `sede`, `delegacion_vence_en`, `token_version + 1`; historial de cambios. `IntegrityError` de los índices parciales → `409 DELEGACION_ACTIVA` | RN-112, RN-113, RN-115, D-13 |
| `terminar_delegacion(db, delegacion, *, motivo_fin, actor_id)` | Restaura `rol = ADMIN_LOCAL`, `sede = sede_original`, `delegacion_vence_en = NULL`, `token_version + 1`; cierra la fila. Idempotente | RN-114 |
| `revocar(db, actor, delegacion_id)` | Exige titular; llama a `terminar_delegacion(REVOCADA)` | RN-117 |
| `procesar_vencimientos_de_delegacion(db, ahora)` | `FOR UPDATE SKIP LOCKED` sobre las vencidas | RN-114 c |
| `vencer_si_corresponde(db, usuario, ahora) -> bool` | Usado por `deps.py` y `autenticar` | RN-114 a, b |

**Cambios en código existente de `users`** (todos del Perfil 1):

- `cambiar_estado`: los dos chequeos de `ULTIMO_SUPERADMIN` cuentan sólo titulares (`delegacion_vence_en IS NULL`); un delegado no cambia el estado de un `SUPERADMIN` (RN-116); al pasar un delegado a `SUSPENDIDO` o `INACTIVO`, `terminar_delegacion(CUENTA_INACTIVA)` antes de cambiar el estado (RN-118).
- `editar_por_admin`: `409 DELEGACION_ACTIVA` si el objetivo es delegado y cambian `rol` o `sede`; `403` si el actor es delegado y el cambio entra o sale de `SUPERADMIN`, o si el objetivo es otra cuenta `SUPERADMIN` (spec v1.0.2: ningún dato, ni correo ni contraseña) (RN-116, RN-118).
- `crear_por_admin`: `403` si el actor es delegado y la cuenta nueva es `SUPERADMIN` (spec v1.0.2, RN-116).
- `config`: `actualizar` rechaza con `403` la edición de `delegacion.*` por un delegado (RN-116). Es el único cambio en `config`, también del Perfil 1.

### 5.3 `deps.py` y `autenticar`

En `_sesion_autenticada`, después de cargar el usuario y antes de comparar `token_version`: si `usuario.delegacion_vence_en` no es `NULL` y ya pasó, se llama a `vencer_si_corresponde`, se confirma y se responde `401 TOKEN_REVOCADO`. Es la única escritura que hace `deps.py`; va en una función de `users` para que `core` no conozca el modelo de delegación más allá de la columna. `autenticar` llama a la misma función antes de chequear el estado, igual que el fin de la suspensión.

### 5.4 Router

`POST /users/delegaciones`, `POST /users/delegaciones/{id}/revocacion`, `GET /users/delegaciones` (con `datos_publicos_por_ids`), registradas antes de `/{usuario_id}`. `/auth/me` suma `delegacion: {vence_en, delegante: DatosPublicosUsuario} | null`.

### 5.5 Tests (`tests/users/test_delegacion.py`)

AC-155…AC-165. AC-155 verifica el alcance con un endpoint de `inventory` y otro de `loans` (sólo lectura, sin tocar esos módulos). AC-158 adelanta el vencimiento escribiendo `vence_en` en el pasado desde el test. AC-164 con dos sesiones en paralelo.

## 6. Frontend

### 6.1 Fase A (`feat/sanciones`)

| Archivo | Cambio |
| --- | --- |
| `features/users/types/index.ts` | DTO espejo de los esquemas de §4.3 |
| `features/users/services/usersApi.ts` | Llamadas a los ocho endpoints (v1.1.0: registrar y anular una falta directa) |
| `features/users/services/disciplina.ts` (+ test) | Textos y colores del semáforo; qué aviso mostrar según `ResultadoLlamado` y `ResultadoFalta` (AC-197); texto de cada falta (vigente, usada, anulada o de un año anterior) y si se puede anular |
| `features/users/components/Semaforo.tsx` | Indicador con `aria-label` ("Estado disciplinario: amarillo"), colores de `useC()` |
| `features/users/components/DisciplinaPanel.tsx` | Historial, "Registrar llamado de atención", "Registrar rotura o pérdida" (avisa que es una falta directa), "Anular" en los llamados pendientes y las faltas directas vigentes, y "Suspender" (sólo con falta vigente) |
| `features/users/pages/UsersPage.tsx` | Columna del semáforo y el panel en el detalle |
| `features/users/pages/ProfilePage.tsx` | "Mi historial disciplinario" para estudiantes y docentes |

### 6.2 Fase B (`feat/delegacion`)

| Archivo | Cambio |
| --- | --- |
| `features/users/services/delegacion.ts` (+ test) | Atajos de duración (1 día, 1 semana, fecha) en la zona del laboratorio (`src/lib/fechas.ts`) y validación contra `max_dias` (`MAX_DIAS_POR_DEFECTO = 90` si no se pudo leer el parámetro) |
| `features/users/components/DelegarDialog.tsx` y `DelegacionesList.tsx` | Delegar y revocar (sólo titulares) |
| `features/auth/types.ts` y `AuthContext.tsx` | `delegacion` en el usuario de `/auth/me` |
| `components/layout/MainLayout.tsx` | Franja del delegado. Es del Perfil 1 (layout compartido): el cambio se limita a montar `<FranjaDelegacion />` |

## 7. Verificación por PR

| PR | Comandos | Además |
| --- | --- | --- |
| Backend A y B | `pytest -q`, `alembic heads` (una cabeza), `upgrade → downgrade → upgrade` sobre la base de desarrollo, `python -m app.modules.users.cli procesar-sanciones` dos veces (idempotencia) | Trazabilidad requisito → endpoint → test (spec §13) en la descripción |
| Frontend A y B | `npm run typecheck`, `npm run build`, `npx vitest run` | Recorrido manual: AC-166…AC-168 con un estudiante, un administrador local y un superadministrador |

## 8. Documentación y coordinación

| Momento | Qué |
| --- | --- |
| Al aprobar el spec | ADR-030, estado del Perfil 1 en `AGENTS.md` §3 y `docs/perfiles.md` §4, pedidos CS-01…CS-04 en `MEMORY.md` §5 |
| Antes del PR 1 | CS-01 resuelto por el Perfil 5 (tipos y plantillas); si cambian nombres o claves, se ajusta spec §5.6 como versión editorial |
| Con el PR 1 | `docs/perfiles.md` §5: interfaz `registrar_llamado_de_atencion` y `semaforos_por_ids` publicada (responde C20); aviso al Perfil 3 (CS-03, CS-04) |
| Con la respuesta de la referente | Si sólo cambian valores, se editan los parámetros en el panel. Si cambia una regla (por ejemplo, que el contador no vuelva a cero), versión nueva del spec |
| Al cerrar cada fase | Tareas al día, `MEMORY.md` §1 y bitácora |

## 9. Riesgos

| Riesgo | Mitigación |
| --- | --- |
| CS-01 se demora y bloquea la Fase A | Orden alternativo de §2 (B primero) |
| La escritura en `deps.py` agrega latencia o choca con otra transacción del pedido | Sólo ocurre una vez por delegación vencida; se hace con `_bloquear`, se confirma y se corta el pedido con `401` antes de entrar al endpoint |
| Un módulo de otro perfil guarda el rol o la sede del actor y queda desactualizado al terminar la delegación | CS-06 (informativo); hoy ninguno lo hace (verificado con `git grep "actor.rol"` al abrir el PR 3) |
| `0024` o `0026` chocan con migraciones de otros perfiles | `down_revision` se fija al abrir cada PR; `alembic heads` antes de mergear |
| Una base de desarrollo quedó con la `0024` anterior (sin las columnas nuevas de `faltas`) | Bajar a la `0023` y volver a subir; avisarlo en el PR 1. Se pierden los llamados y las faltas de prueba |
| La referente cambia una regla después de implementar | Las cantidades son parámetros; las reglas están aisladas en `sanciones.py` |

## 10. Historial

| Versión | Fecha | Autor | Cambio |
| --- | --- | --- | --- |
| 1.2.0 | 2026-12-28 | Perfil 1 (con asistencia de IA) | Spec v1.2.0: `ROLES_SANCIONABLES` (estudiantes y docentes) en `users/sanciones.py` y `tieneDisciplina` en el frontend |
| 1.1.0 | 2026-12-22 | Perfil 1 (con asistencia de IA) | Cambios del spec v1.1.0: vigencia por año calendario, falta directa y su anulación, columnas nuevas de `faltas` en la `0024`, sin `sanciones.vigencia_faltas_dias`; suspensión de 30 días y delegación de 90 |
| 1.0.2 | 2026-12-15 | Perfil 1 (con asistencia de IA) | `editar_por_admin` y `crear_por_admin` con los límites nuevos de RN-116 (spec v1.0.2) |
| 1.0.1 | 2026-12-12 | Perfil 1 (con asistencia de IA) | Editorial: la migración de la Fase B es la `0026` |
| 1.0.0 | 2026-12-01 | Perfil 1 (con asistencia de IA) | Plan inicial sobre el spec v1.0.0; aprobado por el Perfil 1 el mismo día |
