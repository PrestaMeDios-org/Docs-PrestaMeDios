# TASKS-15 — Días hábiles, feriados y cierres del laboratorio

> **Spec:** `specs/15-dias-habiles-cierres/spec.md` v1.0.1 (`APROBADO` el 2026-12-24) · **Plan:** `specs/15-dias-habiles-cierres/plan.md` v1.0.0 (`APROBADO` el 2026-12-24) · **Estado:** `APROBADO` el 2026-12-24, sin iniciar
> Marcar `[x]` al cerrar. Cada tarea tiene su verificación; no se pasa a la siguiente con tests en rojo. Cada bloque con código es un PR (plan §2). **Orden:** 0, A y A-F.
> Comandos de backend desde `Backend-PrestaMeDios/` (venv activo, `TEST_DATABASE_URL` definida); de frontend desde `Frontend-PrestaMeDios/`.

---

## Bloque 0 — Preparación

- [x] **T-00 · Aprobación.** Plan y tareas `APROBADO`, con PD-01…PD-06 confirmadas (plan §9).
  *Verificación:* estado y fecha en los dos archivos y en `MEMORY.md` §1.
  ✅ 2026-12-24: aprobados por el Perfil 1; spec v1.0.1 por PD-05.
- [ ] **T-01 · Pregunta.** Q-01 a la referente (¿asuetos y licencias valen para las dos sedes?). No bloquea.
  *Verificación:* fecha de envío anotada.
- [ ] **T-02 · Línea base.** Rama según plan §2; número de migración confirmado; `pytest -q`, `alembic heads`, `npm run typecheck`, `npx vitest run`, `npm run build`.
  *Verificación:* resultados anotados en el PR.

## Bloque A — Calendario (backend `feat/dias-no-habiles`)

- [ ] **A-01 · Tests primero.** `tests/config/test_dias_no_habiles.py` con AC-200…AC-207 y EC-84…EC-86.
  *Verificación:* fallan por lo que falta, no por errores del test.
- [ ] **A-02 · Modelo y migración `0030_config_dias_no_habiles`.** `TipoDiaNoHabil`, `DiaNoHabil`, `CHECK`, índices y `atencion.fines_de_semana` en la semilla (plan §4).
  *Verificación:* `pytest tests/test_migraciones.py tests/config/test_semilla.py`; una sola cabeza. *Cubre:* AC-208.
- [ ] **A-03 · Funciones públicas.** `dia_no_habil`, `dias_no_habiles` y `siguiente_dia_habil` en `config/calendario.py` (plan §5.1).
  *Verificación:* AC-200, AC-201, AC-202, AC-206 y EC-84 en verde; test de NFR-37. *Cubre:* RN-140, RN-141, RN-146.
- [ ] **A-04 · Alta y anulación.** `crear`, `anular`, `registros` y alcance por sede (plan §5.2).
  *Verificación:* AC-203, AC-205, EC-85 y EC-86 en verde, con las dos pruebas de concurrencia. *Cubre:* RN-142, RN-144, RN-145.
- [ ] **A-05 · Carga anual.** `crear_lote` con `ON CONFLICT DO NOTHING`.
  *Verificación:* AC-204 en verde, también con una línea repetida en el mismo pedido. *Cubre:* RN-143.
- [ ] **A-06 · Esquemas y router.** Plan §6.
  *Verificación:* AC-207 en verde; Swagger muestra las rutas con ejemplos. *Cubre:* RN-147.
- [ ] **A-07 · Cierre del backend.** README; `docs/perfiles.md` §5 con las funciones públicas; `pytest -q` completo; `upgrade → downgrade → upgrade`; cobertura de `config` ≥ 90 %; PR.
  *Verificación:* CI en verde.

## Bloque A-F — Pantalla (frontend `feat/dias-no-habiles`)

- [ ] **AF-01 · Tipos, API y lógica pura.** `diasNoHabilesApi.ts` y `diasNoHabiles.ts` con su test (plan §7).
  *Verificación:* `npx vitest run` en verde, con fecha inexistente (`30/02`), motivo vacío, línea repetida y más de 60 líneas.
- [ ] **AF-02 · Pantalla.** `DiasNoHabilesPage` y su entrada en el menú de administración.
  *Verificación:* `npm run typecheck` y `npm run build`.
- [ ] **AF-03 · Recorrido y PR.** `SUPERADMIN`: carga anual con vista previa, repetirla (todo omitido) y un cierre para las dos sedes. `ADMIN_LOCAL`: cierre de su sede y anulación; no ve la carga anual ni puede anular el de las dos sedes. Tema claro y oscuro.
  *Verificación:* capturas en el PR.

## Cierre

- [ ] **Z-01 · Aviso a los Perfiles 3 y 4.** CD-01 y CD-02 con las funciones ya en `develop`. En CD-01, aclarar que `_aprobar` sin ajuste hoy no revalida nada de `config` (plan §1).
  *Verificación:* filas de `docs/coordinacion.md` actualizadas.
- [ ] **Z-02 · Carga de 2027.** Feriados nacionales y provinciales y asuetos de la universidad, en el panel.
  *Verificación:* `GET /api/v1/config/dias-no-habiles` del año los devuelve.
- [ ] **Z-03 · Documentación.** Spec, plan y tareas en `IMPLEMENTADO`/`COMPLETADO` con la trazabilidad contra `develop`; `MEMORY.md` y bitácora. PRE-06 queda cubierto recién cuando `loans` cierre CD-01.
