# TASKS-14 — Anotaciones privadas, historial del usuario y auditoría global

> **Spec:** `specs/14-anotaciones-historial-auditoria/spec.md` v1.0.1 (`APROBADO` el 2026-12-15, ADR-032) · **Plan:** `specs/14-anotaciones-historial-auditoria/plan.md` v1.0.0 (`APROBADO` el 2026-12-15) · **Estado:** `EN CURSO` — Fase A en PR borradores (backend PR #60, frontend PR #45); Fase B verificada el 2026-12-24, falta mergear la entrada del menú del docente; Fase C en PR borradores (backend PR #65, frontend PR #48), apilados sobre los de la Fase A
> Marcar `[x]` al cerrar. Cada tarea tiene su verificación; no se pasa a la siguiente con tests en rojo. Cada bloque con código es un PR (plan §2). **Orden:** A y A-F; B en paralelo; después C y C-F.
> Comandos de backend desde `Backend-PrestaMeDios/` (venv activo, `TEST_DATABASE_URL` definida); de frontend desde `Frontend-PrestaMeDios/`.

---

## Bloque 0 — Preparación

- [x] **T-00 · Documentación de la aprobación.** ADR-032, estado del Perfil 1 en `AGENTS.md` §3 y `docs/perfiles.md` §4 (plan §9), después de que se mergee la reorganización de `MEMORY.md` en curso.
  *Verificación:* PR a `Docs-PrestaMeDios` sin conflictos con `main`.
  ✅ ADR-032 y `docs/perfiles.md` §4 en `main` desde el 2026-12-22 (Docs PR #70); `AGENTS.md` §3 al día el 2026-12-24.
- [ ] **T-01 · Preguntas.** Q-01…Q-03 al próximo correo a la referente; Q-04…Q-06 al equipo.
  *Verificación:* fecha de envío anotada.
- [x] **T-02 · Línea base.** Rama desde `develop` (o desde `feat/delegacion` si SPEC-12 y SPEC-13 siguen sin mergear, plan §1); `pytest -q`, `alembic heads`; `npm run typecheck`, `npm run build`, `npm test`.
  *Verificación:* resultados anotados en el PR del bloque A.
  ✅ 2026-12-15: `feat/notas` sale de `feat/delegacion` (los PR #57…#59 siguen sin mergear); línea base de esa rama, 1055 tests en verde.

## Bloque A — Notas (backend `feat/notas`, GLO-05)

- [x] **A-01 · Tests primero.** `tests/notes/test_notas.py` con AC-169…AC-178, anotados con `# AC-NN` y `pytestmark = pytest.mark.integracion`.
  *Verificación:* fallan por lo que falta (módulo y rutas inexistentes), no por errores del test.
  ✅ 2026-12-15: 29 tests; la primera corrida falló por lo que faltaba (choques con otra corrida sobre la misma base de tests la ensuciaron; la segunda, limpia).
- [x] **A-02 · Modelo y migración `0027_notes_init`.** `VisibilidadNota`, `Nota`, `CHECK`, índices y enum (plan §4.1); línea en `alembic/env.py`.
  *Verificación:* `pytest tests/test_migraciones.py` (AC-179); `alembic heads` con una sola cabeza.
  ✅ 2026-12-15: cuelga de la `0026`. `etiquetas` usa el `ARRAY` de PostgreSQL (el genérico no tiene `contains`, que necesita el filtro por etiqueta).
- [x] **A-03 · Servicio.** `notes/service.py` (plan §4.2): visibilidad, alta con sede, edición con versión, archivo, búsqueda y etiquetas.
  *Verificación:* AC-169…AC-177 en verde. *Cubre:* RN-121…RN-127.
- [x] **A-04 · Esquemas, router y registro.** `schemas.py`, `router.py` con `require_roles`, montado en `main.py` (`/api/v1/notes`).
  *Verificación:* AC-178 en verde; Swagger muestra las rutas con ejemplos. *Cubre:* RN-120.
- [ ] **A-05 · Cierre del backend A.** README (módulo y endpoints); `pytest -q` completo; cobertura de `notes` ≥ 90 % (NFR-34); PR.
  *Verificación:* CI en verde.
  ⏳ 2026-12-15: README actualizado; `pytest -q` completo 1077 en verde (9 tests de `users` fallaron en la primera corrida por otra corrida simultánea sobre la misma base y pasaron solos); cobertura de `notes` 99 %. Falta el PR.
  ✔ 2026-12-15 (segunda pasada): el filtro por una etiqueta inválida (`#`, más de 30 caracteres) respondía `500`; ahora `422 VALIDACION`. Tests nuevos de EC-75 (el delegado ve las dos sedes y al revocar vuelve a la suya), EC-76/RN-127 (el autor que deja de ser administrador) y del filtro inválido: 33 en `tests/notes`. `notes` registrado en `tests/conftest.py`; filas del README fuera del bloque de usuarios. `pytest -q` completo: 1088 en verde, cobertura de `notes` 99 %, una sola cabeza (`0027`). Sin commitear, encima de `1653ec3`.

## Bloque A-F — Notas (frontend `feat/notas`)

- [x] **AF-01 · Tipos, API y lógica pura.** `features/notes/{types,services}` con `notas.test.ts` (plan §7.1).
  *Verificación:* `npm test` en verde.
- [x] **AF-02 · Pantalla.** `NotaTarjeta`, `NotaFormulario`, `NotasPage`; `notes` en `App.tsx`.
  *Verificación:* `npm run typecheck` y `npm run build`.
- [ ] **AF-03 · Recorrido y PR.** AC-189 en el navegador integrado con dos administradores de sedes distintas y un `SUPERADMIN`; tema claro y oscuro (SPEC-10).
  *Verificación:* capturas en el PR.
  ⏳ 2026-12-15: recorrido en el navegador integrado con un Administrador Local de Ushuaia y notas cargadas por un Superadministrador: ve la del equipo de ambas sedes sin "Editar" ni "Archivar", no ve la personal del Superadministrador ni su etiqueta; crea una nota del equipo (etiquetas normalizadas), filtra por etiqueta y archiva. Se corrigió que el chip de la etiqueta filtrada desaparecía al archivar su última nota. Falta el modo oscuro, un administrador de Río Grande y el PR. `npm test` (300), `typecheck` y `build` en verde.
  ✔ 2026-12-15 (segunda pasada, base aparte con cuatro administradores): el autor de Ushuaia crea una nota del equipo y una personal, filtra por etiqueta, busca, edita, archiva y desarchiva; con una edición cambiada en otra pestaña recibe el aviso del `409`, conserva su texto y guarda al segundo intento. Otro administrador de Ushuaia ve la del equipo sin "Editar" ni "Archivar" y no ve la personal; el de Río Grande no ve ninguna; el Superadministrador ve la del equipo con "Archivar" y sin "Editar", y crea una de "Ambas sedes" que el de Río Grande sí ve. Sin errores de consola salvo el `409` esperado. Falta el modo oscuro (el panel del navegador estaba oculto, sin capturas) y el PR.

## Bloque B — Verificación de USR-06 y USR-07 (Docs)

- [x] **B-01 · Recorrido.** Cada fila de spec §5.1 contra `develop` con un estudiante y un docente de cada sede (plan §5).
  *Verificación:* archivo y línea de cada punto anotados acá. *Cubre:* AC-180.
  ✅ 2026-12-24, con un estudiante y un docente de cada sede, cada uno con seis órdenes y seis reservas en todos los estados, incluidas las pasadas. Se recorrió sobre la pila de PR del Perfil 1 integrada; `loans` y `spaces` son los de `develop` (backend `caa16d3`, frontend `a49ba4c`):

  | Punto de spec §5.1 | Resultado | Dónde |
  | --- | --- | --- |
  | Peticiones por estado (USR-06) | Cumple | Pestañas "Equipamiento" y "Espacios" con filtros por estado: `src/features/loans/pages/MisSolicitudesPage.tsx:391-414`. Datos: `app/modules/loans/router.py:90`, `app/modules/spaces/router.py:91` |
  | Fecha de devolución (USR-06) | Cumple | Retiro y devolución con día y hora, y aviso "Demorado": `MisSolicitudesPage.tsx:488-500` |
  | Cancelar en curso (USR-06) | Cumple con el valor por defecto de Q-01 | Órdenes `pendiente` (`MisSolicitudesPage.tsx:504`) y reservas pendientes o aprobadas que no empezaron (`:540`). La orden aprobada sin retirar depende de Q-01 (`CH-01`) |
  | Equipos utilizados (USR-07) | Cumple con el valor por defecto de Q-02 | Lista de órdenes, incluidas las pasadas. No distingue si el equipo ya se devolvió: la orden sigue "Aprobada" (`CH-02`, sólo si Q-02 lo pide) |
  | Aulas reservadas (USR-07) | Cumple | Trae todas las reservas (`src/features/spaces/components/MisReservas.tsx:38`) y muestra las pasadas al final (`misSolicitudesVista.ts:34`). `CH-03` queda cerrado |

  **Falla encontrada:** en `develop` el docente no tiene "Mis Solicitudes" en el menú (`src/components/layout/Sidebar.tsx:356`); sólo llega con el enlace que aparece al enviar una solicitud. Con la entrada agregada (rama `fix/menu-docente-solicitudes`), los docentes de las dos sedes recorrieron todo sin errores. Hasta que entre a `develop`, USR-06 y USR-07 quedan parciales para docentes.
- [x] **B-02 · Pedidos.** `CH-01…CH-03` según el resultado de B-01 y de Q-01 y Q-02, en el registro de coordinación.
  *Verificación:* pedidos con fecha y destinatario.
  ✅ 2026-12-24: `CH-03` cerrado en `docs/coordinacion.md`. `CH-01` y `CH-02` ya estaban registrados (2026-12-15, Perfil 3) y esperan a Q-01 y Q-02.
- [x] **B-03 · Trazabilidad.** Spec §13 con los tests de SPEC-05 y SPEC-08 que cubren USR-06 y USR-07.
  *Verificación:* cada fila con al menos un test o un pedido abierto.
  ✅ 2026-12-24: spec §13 (v1.0.1, editorial).

## Bloque C — Auditoría (backend `feat/auditoria`, USR-08)

- [x] **C-01 · Tests primero.** `tests/audit/test_movimientos.py` con AC-181…AC-187 (AC-188 si SPEC-13 está en la base).
  *Verificación:* fallan por lo que falta.
  ✅ 2026-12-24: la primera corrida falló por `ModuleNotFoundError: app.core.auditoria`. AC-188 entra porque la rama sale de `feat/notas`, que ya tiene SPEC-13.
- [x] **C-02 · Contrato.** `app/core/auditoria.py` con `TipoMovimiento`, `Movimiento` y `FuenteMovimientos` (plan §6.1).
  *Verificación:* `pytest tests/core` en verde.
- [x] **C-03 · Fuentes del Perfil 1.** `movimientos_de_cuentas` y `config.movimientos`; las de sanciones y delegaciones si SPEC-13 está en la base (plan §6.2).
  *Verificación:* AC-181 y AC-185 en verde. *Cubre:* RN-131, RN-133.
  ✅ 2026-12-24: las tres de `users` van en `users/auditoria.py`. En `SANCION` y `DELEGACION`, `clave_orden` es `id * 10 + n`: salen de varias tablas o de una fila con dos fechas, y los ids se repiten. Más estricto que el spec: de una edición se nombran los campos, sin ningún valor; el motivo de un cambio de estado y el valor de un correo de contacto no se muestran.
- [x] **C-04 · Servicio, cursor y alcance.** `audit/fuentes.py` y `audit/service.py` (plan §6.3).
  *Verificación:* AC-182…AC-184 y AC-186 en verde. *Cubre:* RN-130, RN-132, RN-134, RN-135.
  ✅ 2026-12-24. **Cambio respecto del plan §6.3:** descartar los repetidos con la misma fecha no alcanza si hay más empates que el tamaño de la página (se perdían movimientos o el cursor no avanzaba). El servicio pide más a la fuente en ese caso; el contrato no cambia (EC-79). `fuentes_pendientes` trae sólo los módulos que interesan al filtro de tipo.
- [x] **C-05 · CSV, router y migración `0028_audit_parametro`.** `audit/csv.py`, `router.py` en `main.py` (`/api/v1/audit`), clave `auditoria.max_dias_consulta` en la semilla (plan §6.4).
  *Verificación:* AC-187 en verde; `tests/config/test_semilla.py` en verde. *Cubre:* RN-136.
  ✅ 2026-12-24. **Cambios respecto del plan §6.3:** el CSV se arma completo antes de responder, sin `StreamingResponse`: si falla a mitad de camino responde un error y no un archivo cortado que parece completo. Se separa con `;`, que es lo que abre bien Excel en español, y los textos que empiezan como una fórmula se neutralizan. La `0028` cuelga de la `0027`.
- [ ] **C-06 · Cierre del backend C.** README; `docs/perfiles.md` §5 con el contrato `movimientos` para `CH-04…CH-06`; `pytest -q`; cobertura de `audit` ≥ 90 %; `EXPLAIN` de las consultas de cada fuente; PR.
  *Verificación:* CI en verde; NFR-33 con 100 000 movimientos de prueba en el rango por defecto.
  ⏳ 2026-12-24: README y `docs/perfiles.md` §5 listos. `pytest -q` completo: 1165 en verde (en cinco partes, PostgreSQL 18, Python 3.14); cobertura de `audit` 100 %; una sola cabeza (`0028`); `upgrade → downgrade → upgrade` correcto, también hasta `base`. NFR-33 con 100 000 movimientos (todos de `users` y `config`): 72 ms la página más lenta en 40 por rol, con 7 y con 90 días. `EXPLAIN`: recorre la tabla entera en 10 a 15 ms, así que no se agregó ningún índice. En PR borrador (backend PR #65); falta la CI, que corre cuando apunte a `develop`.

## Bloque C-F — Auditoría (frontend `feat/auditoria`)

- [x] **CF-01 · API y lógica pura.** `features/audit/services` con `auditoria.test.ts` (plan §7.2).
  *Verificación:* `npm test` en verde.
- [x] **CF-02 · Pantalla.** `AuditoriaPage`; `admin-dashboard` renombrada "Auditoría" (D-11).
  *Verificación:* `npm run typecheck` y `npm run build`.
  ✅ 2026-12-24: la sede es la de la barra superior, como en el resto de las pantallas, y no un filtro aparte. La entrada del menú pasa a ADMINISTRACIÓN. Tocar a la persona afectada abre su ficha en "Gestión de Usuarios" (`UsersPage` recibe `abrirId`), con los permisos de la tabla.
- [ ] **CF-03 · Recorrido y PR.** AC-190 con un `ADMIN_LOCAL` y un `SUPERADMIN`: filtros, "Cargar más", CSV y aviso de fuentes pendientes.
  *Verificación:* capturas en el PR.
  ⏳ 2026-12-24: recorrido en el navegador integrado con una base descartable. `SUPERADMIN`: filtros por tipo y persona, "Cargar más" (50 → 100), CSV de la persona filtrada (46 filas, BOM), aviso de fuentes pendientes, rango de más de 90 días rechazado, enlace a la ficha y modo oscuro. `ADMIN_LOCAL`: sólo movimientos de Ushuaia, sin los tipos "Delegación" y "Parámetro". `npx vitest run` (308), `typecheck` y `build` en verde. En PR borrador (frontend PR #48); faltan las capturas.

## Cierre

- [ ] **Z-01 · Respuestas.** Ajustar valores o versionar el spec según Q-01…Q-06.
- [ ] **Z-02 · Fuentes de otros perfiles.** Cuando `loans` y `spaces` expongan `movimientos` (`CH-04…CH-06`), verificar que aparecen en el panel sin cambios en `audit` (RN-134).
- [ ] **Z-03 · Documentación.** Spec, plan y tareas en `IMPLEMENTADO`/`COMPLETADO` con la trazabilidad de §13 verificada contra `develop`; estado del Perfil 1 y bitácora.
