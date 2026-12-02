# TASKS-13 — Llamados de atención, faltas y suspensión automática; delegación temporal del Superadministrador

> **Spec:** `specs/13-sanciones-delegacion/spec.md` v1.0.0 (`APROBADO` el 2026-12-01, ADR-030) · **Plan:** `specs/13-sanciones-delegacion/plan.md` v1.0.0 (`APROBADO` el 2026-12-01) · **Estado:** `APROBADO` el 2026-12-01, sin iniciar
> Marcar `[x]` al cerrar. Cada tarea tiene su verificación; no se pasa a la siguiente con tests en rojo. Cada bloque es un PR (plan §2). **Orden de merge: A, A-F, B, B-F**; si CS-01 se demora, B y B-F primero (plan §2).
> Comandos de backend desde `Backend-PrestaMeDios/` (venv activo, `TEST_DATABASE_URL` definida); de frontend desde `Frontend-PrestaMeDios/`.

---

## Bloque 0 — Preparación

- [ ] **T-00 · Documentación de la aprobación.** ADR-030, estado del Perfil 1 en `AGENTS.md` §3 y `docs/perfiles.md` §4, pedidos CS-01…CS-04 en `MEMORY.md` §5 (plan §8).
  *Verificación:* PR a `Docs-PrestaMeDios` sin conflictos con `main`.
- [ ] **T-01 · Correo a la referente.** Q-01…Q-06 en el correo D6 (antes del vie 04/12; lo envía el Perfil 1).
  *Verificación:* fecha de envío anotada en `MEMORY.md` §6.
- [ ] **T-02 · CS-01 con el Perfil 5.** Nombres de los tipos (`SANCION_FALTA` y `SANCION_SUSPENSION` o un único `SANCION`), claves de `datos` y plantillas; si cambian, ajuste editorial de spec §5.6.
  *Verificación:* tipos en `develop` de `notifications` o decisión de invertir el orden (plan §2).
- [ ] **T-03 · Línea base.** `develop` actualizado; `pytest -q`, `alembic heads` (una sola cabeza); `npm run typecheck`, `npm run build` y `npx vitest run`.
  *Verificación:* resultados anotados en el PR del bloque A.

## Bloque A — Sanciones (backend `feat/sanciones`, USR-09)

- [ ] **A-01 · Tests primero.** `tests/users/test_sanciones.py` con AC-138…AC-153, anotados con `# AC-NN` y `pytestmark = pytest.mark.integracion`.
  *Verificación:* fallan por lo que falta (`404` de las rutas, tablas inexistentes), no por errores del test.
- [ ] **A-02 · Modelo y migración `0024_users_sanciones`.** `LlamadoAtencion`, `Falta`, `UsuarioHistorialEstado.origen`, índices parciales y siembra de `sanciones.*` (plan §4.1).
  *Verificación:* `pytest tests/test_migraciones.py` (AC-154); `upgrade → downgrade → upgrade` sobre la base de desarrollo; `alembic heads` con una sola cabeza.
- [ ] **A-03 · Registrar llamado, falta y suspensión automática.** `users/sanciones.py`: `registrar_llamado_de_atencion`, `registrar_llamado`, `_suspender` y los avisos (plan §4.2).
  *Verificación:* AC-138…AC-141, AC-144, AC-145, AC-152 y AC-153 en verde. *Cubre:* RN-100…RN-102, RN-104, RN-108…RN-110.
- [ ] **A-04 · Suspender, anular y levantar.** `suspender_por_sancion`, `anular_llamado`; levantar reutiliza `PATCH /users/{id}/estado`.
  *Verificación:* AC-142, AC-143, AC-146 y AC-147 en verde. *Cubre:* RN-103, RN-105, RN-106, RN-111.
- [ ] **A-05 · Lecturas y semáforo.** `historial_disciplinario`, `semaforos_por_ids`; `estado_disciplinario` en `UsuarioDetalle` y `UsuarioResumen`.
  *Verificación:* AC-149…AC-151 en verde; el directorio hace una sola consulta extra por página. *Cubre:* RN-107, P6.
- [ ] **A-06 · Router y errores.** Seis rutas (plan §4.3), fijas antes de `/{usuario_id}`; `SIN_FALTA_VIGENTE` y `LLAMADO_NO_ANULABLE` en `error_responses`.
  *Verificación:* Swagger (`/docs`) muestra las rutas con ejemplos; `pytest tests/users -q` en verde.
- [ ] **A-07 · CLI y `crontab`.** `procesar-sanciones` (sólo suspensiones por ahora); línea en `deploy/crontab`, `MONITOREO_PING_SANCIONES` en `deploy/.env.prod.example` y `docs/operacion.md` (CS-05).
  *Verificación:* AC-148 en verde; correrla dos veces seguidas procesa 0 la segunda.
- [ ] **A-08 · Cierre del backend A.** README (sanciones y la interfaz pública); `pytest -q` completo; PR hacia `develop` con la trazabilidad de spec §13.
  *Verificación:* CI en verde; `alembic heads` con una sola cabeza después de rebasar sobre `develop`.

## Bloque A-F — Sanciones (frontend `feat/sanciones`)

- [ ] **AF-01 · Tipos, API y lógica pura.** DTO, `usersApi.ts` y `services/disciplina.ts` con su test (plan §6.1).
  *Verificación:* `npx vitest run` en verde.
- [ ] **AF-02 · Semáforo y panel.** `Semaforo.tsx` y `DisciplinaPanel.tsx`; columna en el directorio y panel en el detalle de `UsersPage.tsx`.
  *Verificación:* `npm run typecheck` y `npm run build`. *Cubre:* AC-166, AC-167.
- [ ] **AF-03 · Perfil propio.** "Mi historial disciplinario" en `ProfilePage.tsx` para estudiantes.
  *Verificación:* recorrido manual con un estudiante con un llamado y una falta.
- [ ] **AF-04 · Cierre del frontend A.** Recorrido manual de AC-166 y AC-167 (administrador local: tres llamados → falta → suspender; superadministrador: levantar) en Chrome; PR hacia `develop`.
  *Verificación:* capturas en el PR.

## Bloque B — Delegación (backend `feat/delegacion`, GLO-01)

- [ ] **B-01 · Tests primero.** `tests/users/test_delegacion.py` con AC-155…AC-165.
  *Verificación:* fallan por lo que falta, no por errores del test.
- [ ] **B-02 · Modelo y migración `0025_users_delegacion`.** `DelegacionSuperadmin`, índices únicos parciales, `usuarios.delegacion_vence_en` y `delegacion.max_dias` (plan §5.1).
  *Verificación:* `pytest tests/test_migraciones.py`; `alembic heads` con una sola cabeza.
- [ ] **B-03 · Delegar, terminar y revocar.** `users/delegacion.py` con bloqueo en orden de id (plan §5.2).
  *Verificación:* AC-155…AC-157, AC-160 y AC-164 en verde. *Cubre:* RN-112, RN-113, RN-115, RN-117.
- [ ] **B-04 · Vencimiento.** `vencer_si_corresponde` en `deps.py` y `autenticar`; `procesar_vencimientos_de_delegacion` en `procesar-sanciones` (plan §5.3).
  *Verificación:* AC-158 y AC-159 en verde; sin consultas nuevas en un pedido normal (NFR-29). *Cubre:* RN-114.
- [ ] **B-05 · Límites del delegado y protecciones.** Cambios en `cambiar_estado`, `editar_por_admin` y `config.actualizar` (plan §5.2).
  *Verificación:* AC-161…AC-163 en verde; los tests existentes de `tests/users/test_estado.py`, `test_edicion.py` y `tests/config/` siguen en verde. *Cubre:* RN-116, RN-118, RN-119.
- [ ] **B-06 · Router y `/auth/me`.** Tres rutas de `/users/delegaciones` y `delegacion` en `/auth/me`.
  *Verificación:* AC-165 en verde; `git grep "actor.rol\|actor.sede"` en los módulos de otros perfiles no muestra copias guardadas del rol (CS-06).
- [ ] **B-07 · Cierre del backend B.** README; `pytest -q` completo; PR hacia `develop`.
  *Verificación:* CI en verde.

## Bloque B-F — Delegación (frontend `feat/delegacion`)

- [ ] **BF-01 · Lógica pura.** `services/delegacion.ts` con su test: atajos de duración en la zona del laboratorio y tope de `max_dias`.
  *Verificación:* `npx vitest run` en verde.
- [ ] **BF-02 · Delegar y revocar.** `DelegarDialog.tsx` y `DelegacionesList.tsx`, visibles sólo para titulares.
  *Verificación:* `npm run typecheck` y `npm run build`.
- [ ] **BF-03 · Franja del delegado.** `delegacion` en `AuthContext.tsx` y `<FranjaDelegacion />` en `MainLayout.tsx`.
  *Verificación:* AC-168 en el recorrido manual (delegar por una hora, ver la franja, adelantar el vencimiento y volver al login).
- [ ] **BF-04 · Cierre del frontend B.** PR hacia `develop` con capturas.
  *Verificación:* CI en verde.

## Cierre

- [ ] **Z-01 · Respuestas de la referente.** Ajustar parámetros o versionar el spec según plan §8.
- [ ] **Z-02 · Documentación.** `docs/perfiles.md` §5 con la interfaz de sanciones publicada (C20 cerrado), `MEMORY.md` §1, bitácora y estado `IMPLEMENTADO` en spec, plan y tareas.
- [ ] **Z-03 · Correo de los avisos (CS-02).** Cuando exista la Fase C de SPEC-06, pasar `por_correo=True` en los avisos de sanciones (cambio de una línea, con su test).
