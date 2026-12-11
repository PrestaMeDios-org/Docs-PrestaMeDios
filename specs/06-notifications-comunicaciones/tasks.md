# TASKS-06 — Comunicaciones y notificaciones (`notifications`)

> **Spec:** `specs/06-notifications-comunicaciones/spec.md` v1.1.2 · **Plan:** `specs/06-notifications-comunicaciones/plan.md` v1.1.0 · **Estado:** `APROBADO` (2026-11-07); **Fases A y B cerradas** (A: 2026-11-27, B: 2026-12-05) · **Fecha:** 2026-11-07 · **Perfil:** 5
> Alcance: Fases A y B. Marcar `[x]` al cerrar. Cada tarea tiene su verificación; no se pasa a la siguiente con tests en rojo.
> Comandos de backend desde `Backend-PrestaMeDios/` (venv con **Python 3.12** activo, `TEST_DATABASE_URL` definida); de frontend desde `Frontend-PrestaMeDios/`.

---

## Bloque 0 — Preparación

- [x] **T-00 · Línea base.** Actualizar `develop` en backend y frontend. Crear `feat/notifications-comunicados` en los dos repos. Correr `pytest -q`, `npm run typecheck`, `npm run build` y `npm test`, y anotar el resultado inicial.
  *Verificación:* resultados anotados en el PR; si algo falla de entrada, se informa antes de seguir (la suite completa no se corre desde el 2026-10-23).
  *Cerrada 2026-11-07.* Ramas `feat/notifications-comunicados` creadas desde `develop` (backend `3ffed99`, que ya incluye el PR \#21 de `loans`; frontend `0a5ff37`). Entorno: Python 3.12.10, PostgreSQL 16 en Docker (puerto 5433), migraciones hasta `0010` (sigue siendo la cabeza). **Backend:** 496 pasan, 1 falla: `tests/users/test_datos_publicos.py::test_datos_publicos_solo_tiene_id_nombre_y_apellido_e_inmutable` (DT-30), que **también falla con 3.12.10** (`TypeError: super(type, obj)…`). No es de este módulo; se informa al Perfil 1. **Frontend:** `typecheck` y `build` en verde; `npm test` 52 tests en verde (8 archivos).
- [x] **T-01 · Conformidades.** Pedir al Perfil 1 conformidad para los cambios de `tests/conftest.py` (`_TABLAS` e import) y de `src/App.tsx` (montar `NewsPage`), con el diff exacto (plan §6, C-N03).
  *Verificación:* respuesta registrada en `MEMORY.md` §5. `conftest.py` bloquea B-A04; `App.tsx` bloquea sólo F-A06.
  *Cerrada 2026-11-07:* el Perfil 1 dio conformidad (la informó el Perfil 5). Cubre también los cambios de una línea en `app/main.py` y `alembic/env.py` (plan §6).

## Fase A — Comunicados y portal (NOV-01, NOV-02)

> **Cierre 2026-11-27.** Fase A terminada: PRs mergeados (backend \#22 el 2026-11-08, frontend \#12 el 2026-11-09, Docs \#12). Verificada otra vez sobre `develop` el 2026-11-22, después de los cambios de SPEC-09, SPEC-10 y SPEC-11: backend 987 tests en verde (cobertura de `notifications` 97 %; la portada M-02 de SPEC-10 es la que baja el promedio), frontend 266 tests, `typecheck` y `build`. Recorrido manual en el navegador del 2026-11-27 sin observaciones.

> **Resumen al 2026-11-07.** Backend completo: 54 tests nuevos de `notifications` (cobertura 100 %); suite completa 550 pasan y 1 falla (DT-30, ajeno). Migración `0013` probada con `upgrade` → `downgrade -1` → `upgrade` y una sola cabeza. Frontend: 17 tests nuevos (69 en total), `typecheck` y `build` en verde. Prueba punta a punta contra la API local (login, alta global, listado, horario de `config`, `422 SEDE_REQUERIDA`). Desvío: las fechas de las respuestas se normalizan a la zona del laboratorio (antes salían en UTC o en `-03:00` según de dónde vinieran). Pendiente: recorrido manual en el navegador de NTF-24 y NTF-25 con estudiante, `ADMIN_LOCAL` y `SUPERADMIN`.

### Backend: contratos, modelos y migración (API-First)

- [x] **B-A01 · Enums y esquemas.** `notifications/enums.py` (los tres enums) y, en `schemas.py`, los esquemas de comunicados: `ComunicadoCreate` (con `model_validator` que rechaza sede y global juntos), `ComunicadoUpdate` (al menos un campo; `vence_en` con `model_fields_set`), `ComunicadoEstadoUpdate`, `ComunicadoResponse` y `ComunicadosPage`. `Field(..., examples=[...])` en todos.
  *Verificación:* `python -c "from app.modules.notifications import schemas"` sin errores. *Cubre:* NTF-03 (validación), NTF-10.
- [x] **B-A02 · Modelos.** `Comunicado` y `Notificacion` en `models.py`, con `CHECK` e índices de spec §7.
  *Verificación:* `python -c "from app.modules.notifications import models"`; la suite existente sigue en verde.
- [x] **B-A03 · Migración `0013_notifications_init`.** Las dos tablas, los dos enums, los `CHECK` con SQL directo y los índices (incluido el parcial). `downgrade` reversible que no toca `sede_enum`. Registrar el modelo en `alembic/env.py`.
  *Verificación:* `alembic upgrade head` → `downgrade -1` → `upgrade head` en una base de desarrollo; `alembic heads` muestra una sola cabeza. *Cubre:* NTF-23.
- [x] **B-A04 · Fixtures y test de migración.** Sumar `notificaciones, comunicados` a `_TABLAS` e importar el modelo en `tests/conftest.py` (requiere T-01). `tests/notifications/test_migracion_0013.py`: estructura de las tablas, índices y `CHECK`, e inserción directa de un comunicado global con sede, que tiene que fallar.
  *Verificación:* verde. *Cubre:* NTF-04, NTF-23.

### Backend: servicio y router

- [x] **B-A05 · Alta.** `sede_para_comunicado` y `POST /comunicados` (plan §3.3, puntos 2 y 6). Montar el router en `app/main.py`.
  *Verificación:* `tests/notifications/test_comunicados.py` con alta de `ADMIN_LOCAL` (propia, otra sede, global) y de `SUPERADMIN` (sin nada, con las dos cosas, con cada una); `vence_en` pasado. *Cubre:* NTF-02, NTF-03, NTF-11.
- [x] **B-A06 · Lectura.** `GET /comunicados` y `GET /comunicados/{id}` con alcance, vigencia, `incluir_archivados`, paginación y `autor` con `datos_publicos_por_ids` (plan §3.3, puntos 3 a 5).
  *Verificación:* tests con comunicados de Ushuaia, Río Grande y globales, vencidos y archivados, para cada rol. *Cubre:* NTF-05, NTF-06, NTF-07, NTF-12.
- [x] **B-A07 · Edición y estado.** `PATCH /comunicados/{id}` y `PATCH /comunicados/{id}/estado` con `FOR UPDATE`, alcance (`404`), idempotencia y `actualizado_en`.
  *Verificación:* tests de edición por otro admin de la misma sede, de la otra sede y de un global; quitar el vencimiento con `null`; archivar y reactivar dos veces. *Cubre:* NTF-09, NTF-10, NTF-11.
- [x] **B-A08 · Seguridad y sesión.** Tests de roles sin permiso en cada ruta de escritura y `401` sin token en todas las rutas de comunicados.
  *Verificación:* tests. *Cubre:* NTF-01 (comunicados), NTF-08.
- [x] **B-A09 · Cierre del backend A.** `pytest -q` completo; `pytest --cov=app/modules/notifications`; revisar `/docs`; sección de `notifications` en el README del backend.
  *Verificación:* suite en verde; NTF-01…12 y 23 con test anotado.

### Frontend

- [x] **F-A01 · Tipos, API y mappers.** `types/index.ts`, las funciones de comunicados en `notificationsApi.ts` y `toComunicado` en `mappers.ts`.
  *Verificación:* `npm run typecheck`; `mappers.test.ts` (alcance "Global" o sede, autor `null` → "Laboratorio", fechas).
- [x] **F-A02 · Reglas del formulario.** `services/alcance.ts` con `mostrarSelectorAlcance` y `validarComunicado`.
  *Verificación:* `alcance.test.ts` (selector oculto para `ADMIN_LOCAL`, obligatorio para `SUPERADMIN`, título y contenido obligatorios, vencimiento pasado). *Cubre:* NTF-25 (lógica).
- [x] **F-A03 · Lista de comunicados.** `hooks/useComunicados.ts` y `ComunicadosList` con carga, error, "No hay comunicados" y texto con `pre-line`.
  *Verificación:* `npm run build`; recorrido manual con estudiante. *Cubre:* NTF-24 (comunicados).
  *Cerrada 2026-11-27:* recorrido manual en el navegador hecho por el Perfil 5 sobre `develop` (ya con los cambios visuales de SPEC-10), con `SUPERADMIN`, `ADMIN_LOCAL` y estudiante de las dos sedes: todo correcto.
- [x] **F-A04 · Formulario y acciones de admin.** `ComunicadoForm` (alta y edición) y botones de archivar y reactivar, con confirmación y errores de `ApiError`.
  *Verificación:* recorrido con `ADMIN_LOCAL` y `SUPERADMIN`. *Cubre:* NTF-25.
  *Cerrada 2026-11-27:* recorrido manual en el navegador hecho por el Perfil 5 sobre `develop` (ya con los cambios visuales de SPEC-10), con `SUPERADMIN`, `ADMIN_LOCAL` y estudiante de las dos sedes: todo correcto.
- [x] **F-A05 · Portal.** `services/portal.ts` y `PortalInfo`, con el horario leído de `config`.
  *Verificación:* cambiar `horario.apertura` desde la pantalla de parámetros y ver el cambio en el portal. *Cubre:* NTF-24 (portal).
  *Cerrada 2026-11-27:* recorrido manual en el navegador hecho por el Perfil 5 sobre `develop` (ya con los cambios visuales de SPEC-10), con `SUPERADMIN`, `ADMIN_LOCAL` y estudiante de las dos sedes: todo correcto.
- [x] **F-A06 · `NewsPage` e integración.** Pestañas en `NewsPage` y montaje en `App.tsx` (requiere T-01).
  *Verificación:* el ítem "Novedades" del menú abre la pantalla; el resto de las pantallas no cambia. Sin conformidad, se omite y se registra.
  *Cerrada 2026-11-27:* recorrido manual en el navegador hecho por el Perfil 5 sobre `develop` (ya con los cambios visuales de SPEC-10), con `SUPERADMIN`, `ADMIN_LOCAL` y estudiante de las dos sedes: todo correcto.
- [x] **F-A07 · Cierre del frontend A.** `npm run typecheck`, `npm run build`, `npm test`; README del frontend.
  *Verificación:* los tres comandos en verde.

## Fase B — Centro de notificaciones (NOV-04)

> **Cierre 2026-12-05.** Fase B terminada: backend PR \#53 y PR \#54 (2026-11-28), frontend PR \#38 (2026-12-01) y Docs PR \#57, todos mergeados. Verificada otra vez sobre `develop` el 2026-12-05: backend 930 tests en verde, cobertura de `notifications` 98 %; frontend 267 tests, `typecheck` y `build`. Recorrido manual de la campanita el mismo día, sin observaciones. Corrección de la revisión del PR \#54: `portada.py` cita ADR-029.

> **Resumen al 2026-11-27.** Backend en `feat/daniel-notificaciones-campanita` (sobre el PR \#53): plantillas, contrato público, 4 endpoints y marcas de la portada quitadas, sin migración. `tests/notifications`: 106 tests en verde, cobertura 100 % en todo lo de este spec (`portada.py` sigue en 90 %). Frontend en `feat/daniel-notificaciones-campanita`: `NotificationBell` en el `Navbar`, sondeo cada 60 s; 272 tests, `typecheck` y `build` en verde. Prueba punta a punta contra la API local con 5 notificaciones de ejemplo: orden con críticas primero, `leer-todas` sólo sobre las normales y aislamiento entre usuarios. Pendiente: recorrido manual de la campanita (NTF-26) y PRs.

> Rama `feat/notifications-campanita`, desde `develop` con la Fase A mergeada (o desde `feat/notifications-comunicados` si todavía no se mergeó).

### Backend

- [x] **B-B01 · Plantillas.** `plantillas.py` con los 10 tipos de spec §6.2, su severidad y sus claves, y `renderizar`.
  *Verificación:* `tests/notifications/test_plantillas.py`: todos los tipos tienen plantilla y se arman sin variables sueltas; clave faltante o sobrante → `ValueError`; ninguna clave es `dni`, `email`, `telefono` ni `password`; las tres críticas son `CRITICA`. *Cubre:* NTF-14, NTF-15, NTF-16.
- [x] **B-B02 · Contrato público.** `crear_notificacion` y `crear_notificaciones` en la sección pública de `service.py`, sin `commit` ni `flush`. Esquema `ReferenciaNotificacion`.
  *Verificación:* `tests/notifications/test_service.py`: con `commit` la fila queda; con `rollback` no; ids repetidos → una por destinatario; lista vacía → `[]`; destinatario `SUSPENDIDO`. *Cubre:* NTF-13, NTF-21, NTF-22.
- [x] **B-B03 · Lectura.** `GET /notificaciones` (orden de plan §3.3, punto 10; `solo_no_leidas`; paginación) y `GET /notificaciones/resumen`.
  *Verificación:* `tests/notifications/test_notificaciones_api.py`: sólo las propias, críticas no leídas primero, conteos correctos. *Cubre:* NTF-17, NTF-18.
- [x] **B-B04 · Marcado.** `PATCH /notificaciones/{id}/leida` y `POST /notificaciones/leer-todas` (plan §3.3, puntos 12 y 13).
  *Verificación:* tests: dos marcados conservan el primer `leida_en`; una ajena → `404`; `leer-todas` deja las críticas sin leer y devuelve `marcadas`. *Cubre:* NTF-17, NTF-19, NTF-20.
- [x] **B-B05 · Sesión.** `401` sin token en todas las rutas de notificaciones; verificar en `/docs` que no exista `POST /notificaciones`.
  *Verificación:* tests. *Cubre:* NTF-01 (notificaciones).
- [x] **B-B07 · Portada oficial (ADR-029).** Quitar las marcas `MOMENTÁNEO (SPEC-10 M-02)` de `portada.py`, la migración `0020`, sus tests, `app/main.py` y `alembic/env.py`, sin cambiar el comportamiento.
  *Verificación:* `grep -rn "MOMENTÁNEO (SPEC-10 M-02" app alembic tests` sin resultados; `pytest tests/notifications` en verde. *Cubre:* SPEC-06 §15.
- [x] **B-B06 · Cierre del backend B.** `pytest -q` completo, cobertura de `notifications` ≥ 90 %, README con el contrato de `crear_notificacion` y un ejemplo de uso (spec §6.3).
  *Verificación:* suite en verde; NTF-13…22 con test anotado.
  *Cerrada 2026-12-05:* 930 tests en verde, cobertura de `notifications` 98 % sobre `develop`; README con el contrato y el ejemplo desde el backend PR \#54.

### Frontend

- [x] **F-B01 · API y mappers.** Funciones de notificaciones en `notificationsApi.ts` y `toNotificacion`.
  *Verificación:* `npm run typecheck`; casos nuevos en `mappers.test.ts`.
- [x] **F-B02 · Consulta periódica.** `services/sondeo.ts` (lógica pura) y `hooks/useResumenNotificaciones.ts` (60 s, pausa con la pestaña oculta, `refrescar()`), plan §7.1.
  *Verificación:* `sondeo.test.ts` con timers falsos: consulta al montar, a los 60 s, no consulta con la pestaña oculta y vuelve a consultar al recuperar el foco.
- [x] **F-B03 · `NotificationBell`.** Número de no leídas, panel con las últimas 20, críticas arriba y destacadas, marcado de las normales al abrir y de las críticas al hacer clic, "Marcar todas como leídas". Sin enlace desde `referencia` (desvío del plan §4.3).
  *Verificación:* recorrido manual con notificaciones creadas desde un script o fixture (normales y críticas). *Cubre:* NTF-26.
  *Cerrada 2026-12-05:* recorrido manual en el navegador hecho por el Perfil 5 sobre `develop`, con un estudiante con 7 notificaciones sin leer (4 críticas) y otro sin ninguna: todo correcto.
- [x] **F-B04 · Integración en `Navbar.tsx`.** Reemplazar la maqueta (`NOTIFICATIONS_DATA` y su estado) por `<NotificationBell />` (C-N06).
  *Verificación:* `grep NOTIFICATIONS_DATA` sin resultados; el resto del `Navbar` se ve y funciona igual.
  *Cerrada 2026-12-05:* recorrido manual en el navegador hecho por el Perfil 5 sobre `develop`, con un estudiante con 7 notificaciones sin leer (4 críticas) y otro sin ninguna: todo correcto.
- [x] **F-B06 · Portada oficial (ADR-029).** Quitar las marcas `MOMENTÁNEO (SPEC-10 M-02)` de `features/notifications`.
  *Verificación:* `grep -rn "MOMENTÁNEO (SPEC-10 M-02" src/features/notifications` sin resultados; `npm test` en verde.
- [x] **F-B05 · Cierre del frontend B.** `npm run typecheck`, `npm run build`, `npm test`; README.
  *Verificación:* los tres comandos en verde.

## Fase C — Correo y alertas de vencimiento (NOV-03, CS-01, CS-02)

> Ramas `feat/daniel-notificaciones-fase-c` (backend y frontend) y `docs/daniel-notificaciones-fase-c`. Spec v1.2.0 §6.4, plan §8.

> **Resumen al 2026-12-08.** Backend: 8 commits (tipos, migración `0025`, `por_correo` y `unica`, `enviar-correos`, `avisar-vencimientos`, crontab, estado del correo en la API y README); `tests/notifications` 128 en verde; suite completa 963 tests en verde, cobertura de `notifications` 96 %. Frontend: 3 commits; 268 tests, `typecheck` y `build` en verde. Los comandos, probados contra una base local: `avisar-vencimientos` termina con código 2 y el mensaje de C-N09 mientras falte la función de `loans`. **NOV-03 y el correo quedan completos cuando existan X-C01 y X-C02.**

### Backend

- [x] **B-C01 · Tipos nuevos.** 6 tipos de §6.4.1 con plantilla, severidad y claves.
  *Verificación:* `test_plantillas.py`. *Cubre:* NTF-27.
- [x] **B-C02 · Columnas de correo.** Modelo y migración `0025_notifications_correo`.
  *Verificación:* `upgrade` → `downgrade -1` → `upgrade`; `alembic heads` con una sola cabeza; `test_migracion_0025.py`. *Cubre:* NTF-34.
- [x] **B-C03 · `por_correo` y `unica`.** En `crear_notificacion` y `crear_notificaciones`.
  *Verificación:* `test_service.py`. *Cubre:* NTF-28, NTF-29.
- [x] **B-C04 · `enviar-correos`.** `dependencias.py`, `correo.py` y el comando.
  *Verificación:* `test_correo.py` con el backend `memoria` y los destinatarios simulados. *Cubre:* NTF-30…NTF-33, NTF-36.
- [x] **B-C05 · `avisar-vencimientos`.** `vencimientos.py` y el comando.
  *Verificación:* `test_vencimientos.py` con las líneas de `loans` simuladas. *Cubre:* NTF-35, NTF-36.
- [x] **B-C06 · Programación.** `deploy/crontab` y `deploy/.env.prod.example`.
  *Verificación:* revisión de las dos líneas y sus variables de latido.
- [x] **B-C07 · Estado del correo en la API.** `por_correo` y `correo_enviado` en `NotificacionResponse`.
  *Verificación:* `test_notificaciones_api.py`. *Cubre:* NTF-37.
- [x] **B-C08 · Cierre del backend C.** Suite completa, cobertura de `notifications` ≥ 90 % y README.

### Frontend

- [x] **F-C01 · Tipos y mappers.** `porCorreo` y `correoEnviado`.
  *Verificación:* `mappers.test.ts`.
- [x] **F-C02 · Campanita.** "También te lo enviamos por correo".
  *Verificación:* `npm run typecheck`, `npm run build`, `npm test`. *Cubre:* NTF-38.
- [x] **F-C03 · Cierre del frontend C.** README.

### Dependencias de otros perfiles (no bloquean el merge)

- [ ] **X-C01 · C-N08 (Perfil 1):** `users.emails_por_ids`. Sin ella `enviar-correos` no envía.
- [ ] **X-C02 · C-N09 (Perfil 3):** `loans.lineas_entregadas_hasta`. Sin ella `avisar-vencimientos` no avisa.

## Bloque D — Documentación y registro

- [x] **D-01 · `MEMORY.md`.** Al cerrar cada fase: snapshot de `notifications` (backend y frontend), conteo de tests, bitácora y, en la Fase B, aviso a los Perfiles 3 y 4 de que el contrato ya está en `develop` (C-N01, C-N02).
  *Verificación:* revisión del Perfil 1.
  *Fase A, 2026-11-27:* snapshot de `notifications`, conteo de tests y bitácora actualizados.
  *Fase B, 2026-12-05:* snapshot, bitácora y aviso a los Perfiles 3 y 4 de que `crear_notificacion` está en `develop` (C-N01, C-N02).
- [x] **D-02 · Estado de los documentos.** Pasar el spec a `IMPLEMENTADO` (Fases A y B), registrar en su historial el desvío de la navegación desde `referencia` y pedir al Perfil 1 que actualice la fila del Perfil 5 en `AGENTS.md` §3 y `docs/perfiles.md` §4.
  *Verificación:* PR de documentación o aprobación del Perfil 1.
  *Fase A, 2026-11-27:* spec v1.0.1 con la Fase A `IMPLEMENTADA` y su desvío (fechas) en el historial. Pedido al Perfil 1 en `MEMORY.md` §5 para actualizar `AGENTS.md` §3 y `docs/perfiles.md` §4. El desvío de la navegación desde `referencia` queda para el cierre de la Fase B.
  *Fase B, 2026-12-05:* spec v1.1.2 con las Fases A y B `IMPLEMENTADAS` y los desvíos de la Fase B (navegación desde `referencia`, sondeo, ADR-029) en su historial. `AGENTS.md` §3 y `docs/perfiles.md` §4 ya los actualizó el Perfil 1 el 2026-12-01.
- [x] **D-03 · PRs.** Un PR por fase y por repo, con la tabla requisito → endpoint → test, el resultado de las pruebas y de la migración, y los puntos de integración tocados (plan §6). Sin commit, push ni merge salvo pedido explícito.
  *Fase A, 2026-11-07:* PRs abiertos hacia `develop` desde `feat/daniel-notificaciones-comunicados`: backend [\#22](https://github.com/PrestaMeDios-org/Backend-PrestaMeDios/pull/22) (5 commits) y frontend [\#12](https://github.com/PrestaMeDios-org/Frontend-PrestaMeDios/pull/12) (4 commits, depende del \#22). La documentación va en la rama `docs/daniel-notificaciones-spec-06`. Queda abierta para la Fase B.
  *Fase B:* backend PR \#53 y PR \#54, frontend PR \#38, Docs PR \#56 y PR \#57, todos mergeados. Cierre: backend y Docs desde `feat/daniel-notificaciones-cierre-fase-b` y `docs/daniel-notificaciones-cierre-fase-b`.

## Orden y dependencias

```
T-00 ─ T-01 (conformidades; en paralelo)
 └─ B-A01 → B-A02 → B-A03 → B-A04 (requiere T-01) → B-A05 → B-A06 → B-A07 → B-A08 → B-A09
B-A01 (contrato estable) ──► F-A01 → F-A02 → F-A03 → F-A04 → F-A05 → F-A06 (requiere T-01) → F-A07
B-A09 ──► B-B01 → B-B02 → B-B03 → B-B04 → B-B05 → B-B06
B-B03 (contrato estable) ──► F-B01 → F-B02 → F-B03 → F-B04 → F-B05
D-01 al cierre de cada fase; D-02 y D-03 al final
```

El frontend de cada fase puede arrancar contra el OpenAPI en cuanto estén los esquemas (B-A01, B-B03).

## Matriz de cobertura (criterio → tarea)

| Criterio | Tarea | Criterio | Tarea |
| :---- | :---- | :---- | :---- |
| NTF-01 | B-A08, B-B05 | NTF-14…16 | B-B01 |
| NTF-02 | B-A05 | NTF-13, 21, 22 | B-B02 |
| NTF-03 | B-A01, B-A05 | NTF-17 | B-B03, B-B04 |
| NTF-04 | B-A04 | NTF-18 | B-B03 |
| NTF-05…07, 12 | B-A06 | NTF-19, 20 | B-B04 |
| NTF-08 | B-A08 | NTF-23 | B-A03, B-A04 |
| NTF-09 | B-A07 | NTF-24 | F-A03, F-A05 |
| NTF-10 | B-A01, B-A07 | NTF-25 | F-A02, F-A04 |
| NTF-11 | B-A05, B-A07 | NTF-26 | F-B03 |

## Historial

| Versión | Fecha | Cambio |
| :---- | :---- | :---- |
| 1.2.0 | 2026-12-08 | Fase C: tareas B-C01…B-C08, F-C01…F-C03 y dependencias X-C01, X-C02 |
| 1.1.1 | 2026-12-05 | Fase B cerrada: B-B06, F-B03 y F-B04 con el recorrido manual; D-01…D-03 cerradas para las Fases A y B |
| 1.1.0 | 2026-11-27 | Fase B: B-B07 y F-B06 (portada oficial, ADR-029); F-B02 con la lógica del sondeo en una función pura (plan §7.1) |
| 1.0.1 | 2026-11-27 | Fase A cerrada: F-A03…F-A06 con el recorrido manual; D-01 y D-02 actualizadas para la Fase A |
| 1.0.0 | 2026-11-07 | Aprobado por el Perfil 5 |
| 0.1.0 | 2026-11-07 | Borrador inicial (Perfil 5) |
