# TASKS-13 — Llamados de atención, faltas y suspensión automática; delegación temporal del Superadministrador

> **Spec:** `specs/13-sanciones-delegacion/spec.md` v1.2.0 (v1.1.1 `APROBADO` el 2026-12-22; v1.0.0 el 2026-12-01, ADR-030) · **Plan:** `specs/13-sanciones-delegacion/plan.md` v1.2.0 · **Estado:** `EN CURSO` — Fase A en PR borrador (backend PR #58, frontend PR #43, apilados sobre SPEC-12 Fase B); Fase B en PR borrador (backend PR #59, frontend PR #44, apilados sobre los de la Fase A)
> Marcar `[x]` al cerrar. Cada tarea tiene su verificación; no se pasa a la siguiente con tests en rojo. Cada bloque es un PR (plan §2). **Orden de merge: A, A-F, B, B-F**; si CS-01 se demora, B y B-F primero (plan §2).
> Comandos de backend desde `Backend-PrestaMeDios/` (venv activo, `TEST_DATABASE_URL` definida); de frontend desde `Frontend-PrestaMeDios/`.

---

## Bloque 0 — Preparación

- [x] **T-00 · Documentación de la aprobación.** ADR-030, estado del Perfil 1 en `AGENTS.md` §3 y `docs/perfiles.md` §4, pedidos CS-01…CS-04 en `MEMORY.md` §5 (plan §8).
  *Verificación:* PR a `Docs-PrestaMeDios` sin conflictos con `main`.
- [ ] **T-01 · Correo a la referente.** Q-01…Q-06 en el correo D6 (antes del vie 04/12; lo envía el Perfil 1).
  *Verificación:* fecha de envío anotada en `MEMORY.md` §6.
- [x] **T-02 · CS-01 con el Perfil 5.** Nombres de los tipos (`SANCION_FALTA` y `SANCION_SUSPENSION` o un único `SANCION`), claves de `datos` y plantillas; si cambian, ajuste editorial de spec §5.6.
  *Verificación:* tipos en `develop` de `notifications` o decisión de invertir el orden (plan §2).
  ✅ 2026-12-11: `LLAMADO_ATENCION`, `SANCION_FALTA` y `SANCION_SUSPENSION` con las claves de spec §5.6, en `develop` con la Fase C de SPEC-06 (backend PR #56). También `por_correo` (CS-02).
- [ ] **T-03 · Línea base.** `develop` actualizado; `pytest -q`, `alembic heads` (una sola cabeza); `npm run typecheck`, `npm run build` y `npx vitest run`.
  *Verificación:* resultados anotados en el PR del bloque A.

## Bloque A — Sanciones (backend `feat/sanciones`, USR-09)

- [x] **A-01 · Tests primero.** `tests/users/test_sanciones.py` con AC-138…AC-153, anotados con `# AC-NN` y `pytestmark = pytest.mark.integracion`.
  *Verificación:* fallan por lo que falta (`404` de las rutas, tablas inexistentes), no por errores del test.
  ✅ 2026-12-11: 43 tests; la primera corrida falló al importar `users.sanciones` y los modelos, que no existían.
- [x] **A-02 · Modelo y migración `0024_users_sanciones`.** `LlamadoAtencion`, `Falta`, `UsuarioHistorialEstado.origen`, índices parciales y siembra de `sanciones.*` (plan §4.1).
  *Verificación:* `pytest tests/test_migraciones.py` (AC-154); `upgrade → downgrade → upgrade` sobre la base de desarrollo; `alembic heads` con una sola cabeza.
  ✅ 2026-12-11: cuelga de `0023_users_sesiones_cerradas` (SPEC-12 Fase B, backend PR #57), que a su vez cuelga de `0025_notifications_correo`. Como la `0025` ya la tomó SPEC-06, la migración de la Fase B será la `0026` (ajuste editorial de spec §6.2 y plan §5.1). `tests/config/test_semilla.py` suma la copia congelada de la `0024`.
- [x] **A-03 · Registrar llamado, falta y suspensión automática.** `users/sanciones.py`: `registrar_llamado_de_atencion`, `registrar_llamado`, `_suspender` y los avisos (plan §4.2).
  *Verificación:* AC-138…AC-141, AC-144, AC-145, AC-152 y AC-153 en verde. *Cubre:* RN-100…RN-102, RN-104, RN-108…RN-110.
- [x] **A-04 · Suspender, anular y levantar.** `suspender_por_sancion`, `anular_llamado`; levantar reutiliza `PATCH /users/{id}/estado`.
  *Verificación:* AC-142, AC-143, AC-146 y AC-147 en verde. *Cubre:* RN-103, RN-105, RN-106, RN-111.
- [x] **A-05 · Lecturas y semáforo.** `historial_disciplinario`, `semaforos_por_ids`; `estado_disciplinario` en `UsuarioDetalle` y `UsuarioResumen`.
  *Verificación:* AC-149…AC-151 en verde; el directorio hace una sola consulta extra por página. *Cubre:* RN-107, P6.
  ✅ 2026-12-11: en lugar de sumar el campo a `UsuarioResumen` (que hereda `UsuarioPublico`, la respuesta de `/auth/me`), el directorio usa `UsuarioDirectorio` y `UsuarioDetalle` suma `estado_disciplinario`; lo calculan `GET /users/{id}` y la suspensión por sanción.
- [x] **A-06 · Router y errores.** Seis rutas (plan §4.3), fijas antes de `/{usuario_id}`; `SIN_FALTA_VIGENTE` y `LLAMADO_NO_ANULABLE` en `error_responses`.
  *Verificación:* Swagger (`/docs`) muestra las rutas con ejemplos; `pytest tests/users -q` en verde.
  ✅ 2026-12-11: `ids` de los semáforos se valida con un patrón (hasta 100 ids, `422`). Un estudiante que no está `ACTIVO` ni `SUSPENDIDO` responde `404`, como uno fuera de alcance. Un llamado de otro usuario responde `404 LLAMADO_NO_ENCONTRADO` (código no listado en spec §7).
- [x] **A-07 · CLI y `crontab`.** `procesar-sanciones` (sólo suspensiones por ahora); línea en `deploy/crontab`, `MONITOREO_PING_SANCIONES` en `deploy/.env.prod.example` y `docs/operacion.md` (CS-05).
  *Verificación:* AC-148 en verde; correrla dos veces seguidas procesa 0 la segunda.
  ✅ 2026-12-11: no existe `docs/operacion.md`; el comando quedó documentado en el README del backend, junto a los de `notifications`.
- [ ] **A-08 · Cierre del backend A.** README (sanciones y la interfaz pública); `pytest -q` completo; PR hacia `develop` con la trazabilidad de spec §13.
  *Verificación:* CI en verde; `alembic heads` con una sola cabeza después de rebasar sobre `develop`.
  ⏳ 2026-12-11: README actualizado; `pytest -q` completo en verde (1021 tests; `users/sanciones.py` al 99 %, `users/router.py` al 100 %). PR borrador #58 (2026-12-12), apilado sobre el backend PR #57 (SPEC-12 Fase B).

## Bloque A2 — Cambios de la v1.1.0 (backend `feat/sanciones`, mismo PR #58)

- [x] **A2-01 · Tests primero.** AC-153 reescrito para el año calendario; AC-191…AC-196 y EC-81…EC-83 en `tests/users/test_sanciones.py`.
  *Verificación:* fallan por lo que falta, no por errores del test.
  ✅ 2026-12-22: la primera corrida falló al importar `registrar_falta_directa`, que no existía. El cambio de año se prueba fijando `sanciones._ahora`.
- [x] **A2-02 · Modelo, migración y parámetro.** Columnas, `CHECK` e índice de `faltas` en la `0024`; quitar `sanciones.vigencia_faltas_dias` de la migración, de `config/seed.py` y del código (plan §4.1).
  *Verificación:* `tests/test_migraciones.py` y `tests/config/test_semilla.py` en verde; `grep -rn vigencia_faltas` sin resultados. *Cubre:* AC-154, D-14, D-15.
  ✅ 2026-12-22: tres `CHECK` en `faltas` (motivo no vacío, anulación coherente, anulada sólo si es directa y sin usar) e índice de vigentes sin las anuladas.
- [x] **A2-03 · Año calendario.** `_es_vigente` y `_falta_vigente` con el año en curso en `ZONA_HORARIA_LAB`, también en los semáforos.
  *Verificación:* AC-153, EC-81 y EC-82 en verde. *Cubre:* RN-102.
  ✅ 2026-12-22.
- [x] **A2-04 · Falta directa.** `registrar_falta_directa` (reexportada en `users/service.py`), `POST /users/{id}/faltas` y la lógica de RN-104 compartida con los llamados.
  *Verificación:* AC-191…AC-193, AC-195 y EC-83 en verde. *Cubre:* RN-137, RN-104, RN-109.
  ✅ 2026-12-22: `_crear_falta` concentra el aviso y RN-104 para los llamados y las faltas directas; `creada_en` se guarda con el mismo instante con el que se cuenta.
- [x] **A2-05 · Anular una falta directa.** `PATCH /users/{id}/faltas/{falta_id}/anulacion` e historial con motivo y anulación.
  *Verificación:* AC-194 y AC-196 en verde. *Cubre:* RN-138, P6.
  ✅ 2026-12-22: una falta directa de un año anterior también responde `409 FALTA_NO_ANULABLE`, porque RN-138 habla de una falta *vigente*; lo aclara la v1.1.1 del spec (§7).
- [ ] **A2-06 · Cierre.** README; `pytest -q` completo; descripción del PR #58 con la trazabilidad nueva y el aviso de bajar a la `0023`.
  *Verificación:* suite completa y CI en verde.
  ⏳ 2026-12-22: README actualizado y `pytest -q` completo en verde (1055 tests). Commit `b92118d` pusheado. Falta actualizar la descripción del PR.

## Bloque A2-F — Cambios de la v1.1.0 (frontend `feat/sanciones`, mismo PR #43)

- [x] **A2F-01 · Falta directa en la ficha.** DTO, `usersApi.ts`, `disciplina.ts` con su test y `DisciplinaPanel.tsx` (plan §6.1).
  *Verificación:* `npm run typecheck`, `npm test` y `npm run build`. *Cubre:* AC-197, spec §5.7.
  ✅ 2026-12-22: `typecheck`, `build` y `npm test` (293) en verde. El historial propio muestra el motivo de la falta, sin quién la registró.
- [ ] **A2F-02 · Recorrido manual de AC-197.** Registrar una rotura, ver el aviso, anularla, y registrar dos para ver la suspensión.
  *Verificación:* capturas en el PR.
  ⏳ 2026-12-22: recorrido hecho en el navegador integrado con un administrador local (rotura → anulación → dos faltas → suspensión hasta el 21/01/2027; la falta de 2025 figura "De un año anterior"), sin errores en consola. Faltan las capturas en el PR.

## Bloque A3 — Docentes, v1.2.0 (backend PR #68 y frontend PR #53, sobre `feat/sanciones`)

- [x] **A3-01 · Backend.** `ROLES_SANCIONABLES` en `users/sanciones.py`; el docente ve sólo semáforos de estudiantes (Q-11).
  *Verificación:* `pytest -q` completo. *Cubre:* RN-100, RN-107, RN-137, AC-140, AC-191, AC-209, AC-210.
  ✅ 2026-12-28: 1062 tests en verde; con `feat/dias-no-habiles` unida, 1206.
- [x] **A3-02 · Frontend.** `tieneDisciplina` en `services/disciplina.ts`, para la ficha y el perfil propio.
  *Verificación:* `npm run typecheck`, `npm test`, `npm run build` y recorrido en el navegador.
  ✅ 2026-12-28: 294 tests en verde. Un administrador local le registra un llamado y una rotura a un docente; el docente los ve en "Mi historial disciplinario".
- [ ] **A3-03 · Llevarlo a las ramas apiladas.** Merge de `feat/sanciones` en `feat/delegacion` y las que siguen; conflictos esperados en `README.md` (backend) y `UsersPage.tsx` (frontend).
  *Verificación:* suites completas en verde en la última rama.

## Bloque A-F — Sanciones (frontend `feat/sanciones`)

- [x] **AF-01 · Tipos, API y lógica pura.** DTO, `usersApi.ts` y `services/disciplina.ts` con su test (plan §6.1).
  *Verificación:* `npx vitest run` en verde.
- [x] **AF-02 · Semáforo y panel.** `Semaforo.tsx` y `DisciplinaPanel.tsx`; columna en el directorio y panel en el detalle de `UsersPage.tsx`.
  *Verificación:* `npm run typecheck` y `npm run build`. *Cubre:* AC-166, AC-167.
  ✅ 2026-12-11: el panel va debajo de la edición de un estudiante. Recorrido en el navegador integrado con un administrador local: tres llamados → aviso de falta → "Suspender" visible → suspensión con fecha; semáforo en el directorio y en la ficha; sin errores en consola.
- [x] **AF-03 · Perfil propio.** "Mi historial disciplinario" en `ProfilePage.tsx` para estudiantes.
  *Verificación:* recorrido manual con un estudiante con un llamado y una falta.
  ⏳ 2026-12-11: implementado y con `typecheck`, `npm test` (286) y `build` en verde; falta el recorrido con un estudiante.
  ✅ 2026-12-24: un estudiante con un llamado y una falta por rotura los ve en "Mi historial disciplinario", con los contadores y sin el nombre de quien los registró.
- [ ] **AF-04 · Cierre del frontend A.** Recorrido manual de AC-166 y AC-167 (administrador local: tres llamados → falta → suspender; superadministrador: levantar) en Chrome; PR hacia `develop`.
  *Verificación:* capturas en el PR.

## Bloque B — Delegación (backend `feat/delegacion`, GLO-01)

- [x] **B-01 · Tests primero.** `tests/users/test_delegacion.py` con AC-155…AC-165.
  *Verificación:* fallan por lo que falta, no por errores del test.
  ✅ 2026-12-12: 33 tests; la primera corrida falló al importar `users.delegacion` y el modelo, que no existían. AC-162 se prueba en el servicio: por la API no hay un actor que pueda desactivar al último titular (el titular no se cambia el estado a sí mismo y el delegado no puede).
- [x] **B-02 · Modelo y migración `0026_users_delegacion`.** `DelegacionSuperadmin`, índices únicos parciales, `usuarios.delegacion_vence_en` y `delegacion.max_dias` (plan §5.1).
  *Verificación:* `pytest tests/test_migraciones.py`; `alembic heads` con una sola cabeza.
  ✅ 2026-12-12: cuelga de la `0024`; ajuste editorial del número en spec v1.0.1 y plan v1.0.1. `tests/config/test_semilla.py` suma su copia congelada.
- [x] **B-03 · Delegar, terminar y revocar.** `users/delegacion.py` con bloqueo en orden de id (plan §5.2).
  *Verificación:* AC-155…AC-157, AC-160 y AC-164 en verde. *Cubre:* RN-112, RN-113, RN-115, RN-117.
- [x] **B-04 · Vencimiento.** `vencer_si_corresponde` en `deps.py` y `autenticar`; `procesar_vencimientos_de_delegacion` en `procesar-sanciones` (plan §5.3).
  *Verificación:* AC-158 y AC-159 en verde; sin consultas nuevas en un pedido normal (NFR-29). *Cubre:* RN-114.
  ✅ 2026-12-12: los tres caminos bloquean primero la fila del usuario y después la delegación (la tarea programada recorre usuarios con `SKIP LOCKED`), para no trancarse entre sí. Avisos `DELEGACION_INICIADA` y `DELEGACION_FINALIZADA` al delegado.
- [x] **B-05 · Límites del delegado y protecciones.** Cambios en `cambiar_estado`, `editar_por_admin` y `config.actualizar` (plan §5.2).
  *Verificación:* AC-161…AC-163 en verde; los tests existentes de `tests/users/test_estado.py`, `test_edicion.py` y `tests/config/` siguen en verde. *Cubre:* RN-116, RN-118, RN-119.
- [x] **B-06 · Router y `/auth/me`.** Tres rutas de `/users/delegaciones` y `delegacion` en `/auth/me`.
  *Verificación:* AC-165 en verde; `git grep "actor.rol\|actor.sede"` en los módulos de otros perfiles no muestra copias guardadas del rol (CS-06).
  ✅ 2026-12-12: `delegacion` va también en las respuestas con token (login, renovar, cambiar contraseña, cerrar sesiones), para que la franja no desaparezca al renovar. `pytest -q` completo en verde (1054 tests; `users/delegacion.py` al 93 %, `core/deps.py` y `users/router.py` al 100 %). CS-06: el `git grep` sólo encuentra lecturas por pedido (`loans/service.py:73` y `:1010`, `notifications/service.py:72`); ningún módulo guarda una copia del rol o la sede del actor.
- [x] **B-08 · Límites nuevos de RN-116 (spec v1.0.2).** En la revisión del backend PR #59 apareció que el delegado podía cambiar el correo o la contraseña de un titular con `PATCH /users/{id}`, o crear un `SUPERADMIN` con `POST /users`, y quedarse con el rol. `editar_por_admin` y `crear_por_admin` responden `403`.
  *Verificación:* tests nuevos de AC-161 en `tests/users/test_delegacion.py`, en rojo antes del cambio y en verde después; `pytest -q` completo. *Cubre:* RN-116.
- [x] **B-09 · Integrar la v1.1.0.** `delegacion.max_dias` en 90 y merge de `feat/sanciones` con el bloque A2.
  *Verificación:* `pytest -q` completo; `alembic heads` con una sola cabeza.
  ✅ 2026-12-22: `delegacion.max_dias` en 90 (`59dd83c`) y merge `6917b83`, con un único conflicto en `config/seed.py`; `pytest -q` completo en verde (1094 tests), con `test_alembic_tiene_una_sola_cabeza`.
- [ ] **B-07 · Cierre del backend B.** README; `pytest -q` completo; PR hacia `develop`.
  *Verificación:* CI en verde.

## Bloque B-F — Delegación (frontend `feat/delegacion`)

- [x] **BF-01 · Lógica pura.** `services/delegacion.ts` con su test: atajos de duración en la zona del laboratorio y tope de `max_dias`.
  *Verificación:* `npx vitest run` en verde.
- [x] **BF-02 · Delegar y revocar.** `DelegarDialog.tsx` y `DelegacionesList.tsx`, visibles sólo para titulares.
  *Verificación:* `npm run typecheck` y `npm run build`.
- [x] **BF-03 · Franja del delegado.** `delegacion` en `AuthContext.tsx` y `<FranjaDelegacion />` en `MainLayout.tsx`.
  *Verificación:* AC-168 en el recorrido manual (delegar por una hora, ver la franja, adelantar el vencimiento y volver al login).
  ✅ 2026-12-12: la franja va en el `aviso` de `MainLayout`, junto al del teléfono. Recorrido en el navegador integrado: un titular delega desde la ficha de un Administrador Local (atajos y fecha, vence a las 23:59 del laboratorio), el delegado ve la franja y "Ambas sedes", y el titular revoca desde la pestaña Delegaciones. Falta adelantar el vencimiento a mano y ver la vuelta al login (lo cubre AC-158 en el backend). `npm test` (291), `typecheck` y `build` en verde.
- [x] **BF-05 · Integrar la v1.1.0.** `MAX_DIAS_POR_DEFECTO` en 90 y merge de `feat/sanciones` con el bloque A2-F.
  *Verificación:* `npm run typecheck`, `npm test` y `npm run build`.
  ✅ 2026-12-22: `MAX_DIAS_POR_DEFECTO` en 90 (`d7da1dd`) y merge `c7c5467`, sin conflictos; `typecheck`, `build` y `npm test` (300) en verde.
- [ ] **BF-04 · Cierre del frontend B.** PR hacia `develop` con capturas.
  *Verificación:* CI en verde.
  ⏳ 2026-12-24: recorridos de los límites y del vencimiento hechos en el navegador. El delegado no ve acciones sobre la titular ni puede asignar `SUPERADMIN`; al vencer, su pestaña vuelve al login y la delegación queda `VENCIDA`. Falta la CI contra `develop`.

## Cierre

- [ ] **Z-01 · Respuestas de la referente.** Ajustar parámetros o versionar el spec según plan §8.
- [ ] **Z-02 · Documentación.** `docs/perfiles.md` §5 con la interfaz de sanciones publicada (C20 cerrado), `MEMORY.md` §1, bitácora y estado `IMPLEMENTADO` en spec, plan y tareas.
- [x] **Z-03 · Correo de los avisos (CS-02).** Cuando exista la Fase C de SPEC-06, pasar `por_correo=True` en los avisos de sanciones (cambio de una línea, con su test).
  ✅ 2026-12-11: la Fase C de SPEC-06 ya estaba en `develop`, así que los avisos salen con `por_correo=True` desde la Fase A (`test_admin_local_registra_un_llamado` verifica `correo_pendiente`).
