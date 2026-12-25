# PLAN-15 — Plan técnico de implementación de SPEC-15

| Campo | Valor |
| --- | --- |
| **Spec** | `specs/15-dias-habiles-cierres/spec.md` (v1.0.1, `APROBADO` el 2026-12-24) |
| **Estado del plan** | `APROBADO` — v1.0.0, 2026-12-24, por el Perfil 1, con PD-01…PD-06 confirmadas (§9) |
| **Perfil** | 1 |
| **Entrega** | Un PR de backend y uno de frontend. La regla en los préstamos es del Perfil 3 (CD-01) y no forma parte de este plan |

---

## 1. Punto de partida (2026-12-24)

| Elemento | Situación | Impacto en el plan |
| --- | --- | --- |
| Migraciones | Cabeza en `develop`: `0025_notifications_correo`. En PR sin mergear: `0023`, `0024`, `0026`, `0027`, `0029`; la `0028` es de SPEC-14 Fase C | La primera libre es la **`0030`**. Se confirma al abrir el PR |
| `config/service.py` | Parámetros, datos por sede y, con SPEC-14 Fase C, `movimientos`. Pasa las 400 líneas | El calendario va en un archivo propio, `config/calendario.py` (PD-01) |
| Permisos | `require_roles`, `resolver_alcance_sede` y `sede_para_alta` en `app/core/deps.py`; `403 SEDE_FUERA_DE_ALCANCE` ya existe | `sede_para_alta` **no sirve** acá: completa la sede del `ADMIN_LOCAL` si no la manda y obliga al `SUPERADMIN` a indicarla, y en este spec "sin sede" significa "las dos" (PD-02) |
| Parámetros | Tipo `BOOLEANO` soportado por `config`; el catálogo se siembra por migración y `tests/config/test_semilla.py` compara cada copia congelada con `config/seed.py` | `atencion.fines_de_semana` sigue el mismo camino que la `0028` |
| `NULLS NOT DISTINCT` | Necesita PostgreSQL 15 o superior. La CI y los dos `compose` usan `postgres:16`; se validó también con 18 | Se puede usar en el índice único de spec §3 |
| Quién consume | `loans` lee `datos_de_sede` en `crear_orden` y en `_validar_ajuste_horario`; `_aprobar` no revalida la franja si no hay ajuste (EC-L11) | CD-01 tiene que sumar una validación en `_aprobar`, no sólo en las dos funciones que ya leen `config` |
| Frontend | `DatePicker` y `GrillaMes` aceptan `infoDia` para marcar días; `features/config` tiene una sola pantalla (`ParametersPage`) | Pantalla nueva; `obtenerDiasNoHabiles` queda lista para el formulario de `loans` |
| Tests | `tests/test_migraciones.py` recorre todas las revisiones y compara el esquema con los modelos | Cubre AC-208 sin un test propio |

---

## 2. Ramas y orden de entrega

| PR | Rama | Base | Contenido | Depende de |
| --- | --- | --- | --- | --- |
| 1 | backend `feat/dias-no-habiles` | `develop` | Tabla, parámetro, funciones públicas y endpoints; migración `0030` | — |
| 2 | frontend `feat/dias-no-habiles` | `develop` | Pantalla "Días no hábiles" y cliente HTTP | PR 1 |

El código no depende de los PR en revisión, pero toca `config/seed.py`, `config/router.py` y `tests/config/test_semilla.py`, igual que SPEC-13, SPEC-14 Fase C y SPEC-09 v1.1.0 (backend PR #63). **Conviene empezar cuando esa pila esté en `develop`.** Si hay que adelantarlo, la rama sale de la punta de la pila y el PR se apila.

---

## 3. Dependencias nuevas

Ninguna.

---

## 4. Modelo y migración `0030_config_dias_no_habiles`

- `app/modules/config/enums.py` (nuevo): `TipoDiaNoHabil(StrEnum)` con `FERIADO`, `ASUETO` y `CIERRE`, persistido como `tipo_dia_no_habil_enum`.
- `app/modules/config/models.py`: `DiaNoHabil` (`dias_no_habiles`) según spec §3. `sede` reutiliza `sede_enum` (`create_type=False` en la migración). `creado_por_id` y `anulado_por_id` con `ON DELETE SET NULL`, como el historial de parámetros; por eso `creado_por_id` admite nulos.
- `CHECK` con nombres cortos (los prefija la `NAMING_CONVENTION`):
  - `rango_valido`: `hasta >= desde AND hasta - desde < 60`;
  - `motivo_no_vacio`: `length(btrim(motivo)) > 0`;
  - `anulacion_coherente`: `anulado_por_id IS NULL OR anulado_en IS NOT NULL`. No exige "los dos o ninguno" en la base: si se borra la cuenta que anuló, `SET NULL` rompería la regla. El servicio siempre escribe los dos.
- Índices, los dos `WHERE anulado_en IS NULL`: `ix_dias_no_habiles_vigentes` por `(desde, hasta)` y el único `uq_dias_no_habiles_vigente` por `(tipo, sede, desde, hasta)` con `postgresql_nulls_not_distinct=True`.
- La migración siembra `atencion.fines_de_semana` (`BOOLEANO`, `false`) con copia congelada y la suma a `config/seed.py`. El `downgrade` borra la clave, la tabla y el enum.

---

## 5. Servicio `config/calendario.py`

### 5.1 Funciones públicas (spec §4)

Las tres se apoyan en `_vigentes(db, sede, desde, hasta)`: registros activos de la sede o sin sede que tocan el rango, ordenados por `(desde, id)`. Con el parámetro de los fines de semana son dos consultas (NFR-37).

| Función | Cómo |
| --- | --- |
| `dias_no_habiles` | Expande en memoria los registros dentro del rango y agrega sábados y domingos con el motivo "Fin de semana". Si coinciden, gana el motivo del registro, que informa más |
| `dia_no_habil` | `dias_no_habiles(db, sede, dia, dia).get(dia)` |
| `siguiente_dia_habil` | Lee los registros activos con `hasta > dia`, sin tope superior, y avanza de a un día en memoria. Termina siempre: los registros son finitos y tienen a lo sumo 60 días |

Ninguna hace `commit` ni `flush`.

### 5.2 Operaciones del panel

| Función | Qué hace | Reglas |
| --- | --- | --- |
| `registros(db, anio)` | Registros que tocan el año, de las dos sedes, con los anulados y los nombres de `datos_publicos_por_ids` | RN-147 |
| `_exigir_alcance(actor, sede)` | `SUPERADMIN`: cualquiera, también sin sede. `ADMIN_LOCAL`: sólo la suya; otra o "las dos", `403 SEDE_FUERA_DE_ALCANCE` | RN-142 |
| `crear(db, actor, datos)` | Alta de uno, con la misma inserción que el lote: si ya hay uno igual, `409 REGISTRO_DUPLICADO` | RN-141 |
| `crear_lote(db, actor, datos)` | Una transacción. `INSERT … ON CONFLICT DO NOTHING … RETURNING` sobre el índice parcial: lo que no vuelve se informa como omitido, también si la misma línea se repite en el pedido o la carga otra persona a la vez | RN-143 |
| `anular(db, actor, id)` | `SELECT … FOR UPDATE`; `404 REGISTRO_NO_ENCONTRADO`, alcance, `409 REGISTRO_YA_ANULADO`; guarda quién y cuándo | RN-144 |

---

## 6. Esquemas y router

| Esquema | Contenido |
| --- | --- |
| `DiaNoHabilCreate` | `tipo`, `sede` (**obligatoria y anulable**: `null` = las dos, PD-02), `desde`, `hasta` (por defecto, igual a `desde`), `motivo` (1–200). `_INPUT_CONFIG`; el rango se valida acá y en la base |
| `CargaAnualCreate` | `anio` y `registros` (1–60). Sólo `FERIADO` o `ASUETO` y todas las fechas dentro del año: si una línea falla, `422` y no se guarda ninguna |
| `RegistroResponse` | El registro con `creado_por` y `anulado_por` (`PersonaPublica`) |
| `CargaAnualResponse` | `creados` y `omitidos` |
| `DiaNoHabilResponse` | `fecha` y `motivo`, sin quién lo cargó (RN-147) |

Rutas en `config/router.py`, con los roles de spec §5. En `GET /dias-no-habiles`, `sede`, `desde` y `hasta` son obligatorios; un rango invertido o de más de 366 días responde `422 RANGO_INVALIDO`, el código que ya usa la auditoría.

---

## 7. Frontend

| Archivo | Cambio |
| --- | --- |
| `features/config/types/index.ts` | DTO espejo de §6 |
| `features/config/services/diasNoHabilesApi.ts` | Las cinco llamadas. `obtenerDiasNoHabiles(sede, desde, hasta)` es la que va a usar `loans` (CD-01) |
| `features/config/services/diasNoHabiles.ts` (+ test) | `leerCargaAnual(texto, anio)`: una línea por día, `dd/mm motivo`; devuelve las válidas y los errores con su número de línea (fecha inexistente, motivo vacío o largo, repetida, más de 60). Textos de rango y de sede |
| `features/config/pages/DiasNoHabilesPage.tsx` | Selector de año, lista (anulados atenuados), alta con `DatePicker`, anulación con confirmación y carga anual con vista previa. El `ADMIN_LOCAL` no ve la carga anual ni el selector de sede, y sólo puede anular los de su sede |
| `types.ts`, `App.tsx`, `Sidebar.tsx` | Pantalla `dias-no-habiles`, "Días no hábiles", en ADMINISTRACIÓN, sólo administradores |

---

## 8. Verificación

| Qué | Cómo |
| --- | --- |
| AC-200…AC-207, EC-84…EC-86 | `tests/config/test_dias_no_habiles.py`, anotados con `# AC-NN`. Fechas fijas, sin depender del día en que corre |
| AC-208 | `tests/test_migraciones.py` y `tests/config/test_semilla.py` |
| NFR-37 | Test que cuenta las consultas de cada función con un rango de 1 y de 366 días |
| Concurrencia | Dos altas iguales en paralelo: un `201` y un `409`. Dos anulaciones: un `200` y un `409` |
| Backend | `pytest -q`; `alembic heads` con una sola cabeza; `upgrade → downgrade → upgrade` |
| Frontend | `npm run typecheck`, `npx vitest run`, `npm run build`; recorrido con un `ADMIN_LOCAL` y un `SUPERADMIN` |

---

## 9. Decisiones del plan

> **Confirmadas el 2026-12-24** por el Perfil 1.

Precisan lo que el spec deja abierto. Ninguna cambia una regla de negocio; PD-05 ajusta el modelo de spec §3, que pasó a la v1.0.1.

| ID | Decisión | Motivo |
| --- | --- | --- |
| PD-01 | Las funciones públicas viven en `app/modules/config/calendario.py` y se importan desde ahí | `service.py` ya mezcla parámetros, sedes y auditoría |
| PD-02 | En el alta, `sede` se manda siempre, aunque sea `null` | Si faltara y se tomara como "las dos", un olvido cerraría los dos laboratorios |
| PD-03 | Se aceptan fechas pasadas | Un paro se suele cargar después; RN-146 lo necesita para no perjudicar al solicitante |
| PD-04 | La carga anual no admite `CIERRE` | RN-143 habla de feriados y asuetos; los cierres se cargan de a uno |
| PD-05 | `anulacion_coherente` no exige el "los dos juntos o ninguno" de spec §3 v1.0.0 | Choca con `ON DELETE SET NULL`. La alternativa es `RESTRICT`: hoy ninguna cuenta se borra, sólo se da de baja |
| PD-06 | Los cambios del calendario no aparecen en la auditoría (USR-08) | El contrato de SPEC-14 no tiene un tipo para esto. La pantalla ya muestra quién cargó y quién anuló. Sumarlo pide una versión nueva de SPEC-14 |

---

## 10. Documentación y coordinación

| Momento | Qué |
| --- | --- |
| Al aprobar | Estado de plan y tareas; fila de SPEC-15 en `MEMORY.md` §1 |
| Con el PR 1 | README del backend; `docs/perfiles.md` §5 con las tres funciones; avisar a los Perfiles 3 y 4 (CD-01, CD-02) que están publicadas |
| Antes de usarlo | Cargar los feriados y asuetos de 2027 en el panel: con la tabla vacía sólo se bloquean los fines de semana |

---

## 11. Riesgos

| Riesgo | Mitigación |
| --- | --- |
| La pila de PR en revisión sigue abierta y cambian los números de migración | §2: empezar cuando entre, o apilar y ajustar `down_revision` |
| `loans` no adopta la regla antes del congelamiento (07/02) | El calendario solo no bloquea nada: GLO-03 queda cubierto y PRE-06 parcial. Avisar al Perfil 3 apenas se apruebe este plan |
| Nadie carga los feriados del año | El formulario muestra la carga anual si el año no tiene registros |

---

## 12. Historial

| Versión | Fecha | Autor | Cambio |
| --- | --- | --- | --- |
| 1.0.0 | 2026-12-24 | Perfil 1 | **Aprobado** con PD-01…PD-06 |
| 0.1.0 | 2026-12-24 | Perfil 1 (con asistencia de IA) | Borrador inicial sobre el spec v1.0.0 |
