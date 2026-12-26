# TASKS-15 — Días hábiles, feriados y cierres del laboratorio

> **Spec:** `specs/15-dias-habiles-cierres/spec.md` v1.0.1 (`APROBADO` el 2026-12-24) · **Plan:** `specs/15-dias-habiles-cierres/plan.md` v1.0.0 (`APROBADO` el 2026-12-24) · **Estado:** `EN CURSO` desde el 2026-12-24
> Marcar `[x]` al cerrar. Cada tarea tiene su verificación; no se pasa a la siguiente con tests en rojo. Cada bloque con código es un PR (plan §2). **Orden:** 0, A y A-F.
> Comandos de backend desde `Backend-PrestaMeDios/` (venv activo, `TEST_DATABASE_URL` definida); de frontend desde `Frontend-PrestaMeDios/`.

---

## Bloque 0 — Preparación

- [x] **T-00 · Aprobación.** Plan y tareas `APROBADO`, con PD-01…PD-06 confirmadas (plan §9).
  *Verificación:* estado y fecha en los dos archivos y en `MEMORY.md` §1.
  ✅ 2026-12-24: aprobados por el Perfil 1; spec v1.0.1 por PD-05.
- [ ] **T-01 · Pregunta.** Q-01 a la referente (¿asuetos y licencias valen para las dos sedes?). No bloquea.
  *Verificación:* fecha de envío anotada.
- [x] **T-02 · Línea base.** Rama según plan §2; número de migración confirmado; `pytest -q`, `alembic heads`, `npm run typecheck`, `npx vitest run`, `npm run build`.
  *Verificación:* resultados anotados en el PR.
  ✅ 2026-12-24: rama `feat/dias-no-habiles` desde `origin/feat/auditoria`, apilada (plan §2) porque la pila espera revisión y el congelamiento es el 07/02. Línea base, la de SPEC-14 Fase C sobre el mismo código: 1165 tests de backend y 308 de frontend. La `0030` cuelga de la `0028`. **La `0029` (backend PR #63) va por otra rama y cuelga de la `0026`:** la que entre segunda se reencadena.

## Bloque A — Calendario (backend `feat/dias-no-habiles`)

- [x] **A-01 · Tests primero.** `tests/config/test_dias_no_habiles.py` con AC-200…AC-207 y EC-84…EC-86.
  *Verificación:* fallan por lo que falta, no por errores del test.
  ✅ 2026-12-24: la primera corrida falló al importar `app.modules.config.calendario`.
- [x] **A-02 · Modelo y migración `0030_config_dias_no_habiles`.** `TipoDiaNoHabil`, `DiaNoHabil`, `CHECK`, índices y `atencion.fines_de_semana` en la semilla (plan §4).
  *Verificación:* `pytest tests/test_migraciones.py tests/config/test_semilla.py`; una sola cabeza. *Cubre:* AC-208.
- [x] **A-03 · Funciones públicas.** `dia_no_habil`, `dias_no_habiles` y `siguiente_dia_habil` en `config/calendario.py` (plan §5.1).
  *Verificación:* AC-200, AC-201, AC-202, AC-206 y EC-84 en verde; test de NFR-37. *Cubre:* RN-140, RN-141, RN-146.
- [x] **A-04 · Alta y anulación.** `crear`, `anular`, `registros` y alcance por sede (plan §5.2).
  *Verificación:* AC-203, AC-205, EC-85 y EC-86 en verde, con las dos pruebas de concurrencia. *Cubre:* RN-142, RN-144, RN-145.
- [x] **A-05 · Carga anual.** `crear_lote` con `ON CONFLICT DO NOTHING`.
  *Verificación:* AC-204 en verde, también con una línea repetida en el mismo pedido. *Cubre:* RN-143.
  ✅ 2026-12-24: el alta individual usa la misma inserción que el lote (`ON CONFLICT DO NOTHING`), en lugar de traducir el `IntegrityError` como decía el plan §5.2: mismo `409 REGISTRO_DUPLICADO`, un solo camino. Se inserta siempre en el mismo orden, para que dos cargas simultáneas no se bloqueen entre sí (con su test).
- [x] **A-06 · Esquemas y router.** Plan §6.
  *Verificación:* AC-207 en verde; Swagger muestra las rutas con ejemplos. *Cubre:* RN-147.
  ✅ 2026-12-24: un `ADMIN_LOCAL` que intenta la carga anual recibe `403 PERMISO_INSUFICIENTE` (la ruta es de otro rol); `SEDE_FUERA_DE_ALCANCE` queda para el alta y la anulación.
- [ ] **A-07 · Cierre del backend.** README; `docs/perfiles.md` §5 con las funciones públicas; `pytest -q` completo; `upgrade → downgrade → upgrade`; cobertura de `config` ≥ 90 %; PR.
  *Verificación:* CI en verde.
  ⏳ 2026-12-24: README y `docs/perfiles.md` §5 listos. `pytest -q` completo: 1199 en verde (en seis partes, PostgreSQL 18, Python 3.14); cobertura de `config` 96 % (`calendario.py`, 100 %); una sola cabeza; `upgrade → downgrade → upgrade` correcto, también hasta `base`. PR borrador: backend #66. Falta la CI, que corre recién cuando el PR apunta a `develop`.

## Bloque A-F — Pantalla (frontend `feat/dias-no-habiles`)

- [x] **AF-01 · Tipos, API y lógica pura.** `diasNoHabilesApi.ts` y `diasNoHabiles.ts` con su test (plan §7).
  *Verificación:* `npx vitest run` en verde, con fecha inexistente (`30/02`), motivo vacío, línea repetida y más de 60 líneas.
- [x] **AF-02 · Pantalla.** `DiasNoHabilesPage` y su entrada en el menú de administración.
  *Verificación:* `npm run typecheck` y `npm run build`.
- [ ] **AF-03 · Recorrido y PR.** `SUPERADMIN`: carga anual con vista previa, repetirla (todo omitido) y un cierre para las dos sedes. `ADMIN_LOCAL`: cierre de su sede y anulación; no ve la carga anual ni puede anular el de las dos sedes. Tema claro y oscuro.
  *Verificación:* capturas en el PR.
  ⏳ 2026-12-24: recorrido hecho en el navegador integrado con una base descartable. `SUPERADMIN`: carga anual con una línea inválida, vista previa, repetirla (todo omitido), cierre para las dos sedes, anulación y tema oscuro. `ADMIN_LOCAL`: cierre de su sede y duplicado rechazado; no ve la carga anual, no puede elegir otra sede ni anular los de las dos. Falta anular con el `ADMIN_LOCAL` en el navegador (cubierto por AC-203) y las capturas en el PR (frontend #49, borrador).

## Cierre

- [ ] **Z-01 · Aviso a los Perfiles 3 y 4.** CD-01 y CD-02 con las funciones ya en `develop`. En CD-01, aclarar que `_aprobar` sin ajuste hoy no revalida nada de `config` (plan §1).
  *Verificación:* filas de `docs/coordinacion.md` actualizadas.
- [ ] **Z-02 · Carga de 2027.** Feriados nacionales y provinciales y asuetos de la universidad, en el panel.
  *Verificación:* `GET /api/v1/config/dias-no-habiles` del año los devuelve.
  ⏳ 2026-12-25: lista para la carga anual, probada contra el endpoint. Fechas tomadas de medios y de la justicia provincial, no del Boletín Oficial: confirmarlas antes de cargar. Faltan el 20/11 (traslado sin definir), los puentes turísticos y los asuetos de la universidad.

  ```text
  01/01 Año Nuevo
  08/02 Carnaval
  09/02 Carnaval
  24/03 Día de la Memoria
  26/03 Viernes Santo
  02/04 Día del Veterano y de los Caídos en Malvinas
  25/05 Revolución de Mayo
  01/06 Día de la Provincia (Ley provincial 7)
  21/06 Paso a la Inmortalidad de Güemes (trasladado del 17/06)
  09/07 Día de la Independencia
  16/08 Paso a la Inmortalidad de San Martín (trasladado del 17/08)
  11/10 Respeto a la Diversidad Cultural (trasladado del 12/10)
  25/11 Feriado provincial (Ley provincial 1389)
  08/12 Inmaculada Concepción
  ```
- [ ] **Z-03 · Documentación.** Spec, plan y tareas en `IMPLEMENTADO`/`COMPLETADO` con la trazabilidad contra `develop`; `MEMORY.md` y bitácora. PRE-06 queda cubierto recién cuando `loans` cierre CD-01.
