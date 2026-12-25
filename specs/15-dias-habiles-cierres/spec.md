# SPEC-15 — Días hábiles, feriados y cierres del laboratorio

| Campo | Valor |
| --- | --- |
| **ID** | SPEC-15 |
| **Perfil responsable** | Perfil 1 (`config`). La regla en los préstamos la implementa el Perfil 3 (§9) |
| **Estado** | `APROBADO` — 2026-12-22 por el Perfil 1, con las recomendaciones de §8 (D-01…D-05); v1.0.1 el 2026-12-24, junto con `plan.md` y `tasks.md` |
| **Versión** | 1.0.1 |
| **Requisitos cubiertos** | **GLO-03** (días de atención como configuración) y el dato que necesita **PRE-06** (retiro y devolución en horario de atención). Extiende a los préstamos lo que GLO-04 ya hace en `spaces` |
| **Responde a** | Pedido del Perfil 3 del 2026-11-11 ("Días de atención y cierres para préstamos"), pregunta 4 de `MEMORY.md` §6, pregunta 1 de SPEC-05 §15.2 y D-09 de SPEC-09 |
| **Depende de** | SPEC-01 y SPEC-09 (`config`), `IMPLEMENTADO` |
| **Módulos afectados** | Backend: `config` · Frontend: `features/config` |
| **Módulos ajenos** | No se modifica ninguno: `loans` y `spaces` van como coordinación (§9) |

> **Regla SDD:** spec `APROBADO`. Un cambio de alcance o de contrato se propone como versión nueva y vuelve a aprobarse.

> **Numeración:** `RN-140…`, `AC-200…`, `EC-84…`, `NFR-37`. Coordinación `CD-01…`. La migración es la primera libre al abrir el PR (`0027` y `0028` son de SPEC-14).

---

## 1. Resumen

La referente respondió que los equipos se retiran y se devuelven **sólo en días hábiles** (ni fines de semana, ni feriados, ni asuetos) y que los **cierres imprevistos** (paros, mantenimiento, licencias) también tienen que bloquear los préstamos. Hoy nada lo impide: `loans` valida la hora, no el día.

`config` pasa a guardar un calendario de **días no hábiles** por sede, que se carga por año (feriados y asuetos) o a mano (cierres), y publica una función para que `loans` lo consulte.

**Fuera del alcance:** traer los feriados de un servicio externo; cierres por horas (un cierre abarca días completos); cancelar o mover solos los préstamos afectados; reemplazar los bloqueos de `spaces` (GLO-04).

## 2. Reglas de negocio

| ID | Regla |
| --- | --- |
| RN-140 | **Día hábil.** Un día es hábil para una sede si no es sábado ni domingo y no lo cubre ningún registro activo del calendario para esa sede. El fin de semana se controla con el parámetro `atencion.fines_de_semana` (`BOOLEANO`, `false`), para no fijarlo en el código (P8) |
| RN-141 | **Registros.** Cada uno tiene tipo (`FERIADO`, `ASUETO`, `CIERRE`), fecha desde y hasta (inclusive, hasta 60 días), motivo obligatorio (1–200 caracteres) y sede. Sin sede, vale para las dos |
| RN-142 | **Quién carga.** El `ADMIN_LOCAL` carga y anula registros de su sede. Los que valen para las dos sedes y la carga anual son del `SUPERADMIN`. Fuera de su alcance: `403 SEDE_FUERA_DE_ALCANCE` |
| RN-143 | **Carga anual.** Se cargan en un solo pedido los feriados y asuetos de un año, todo o nada. Una fecha que ya tiene un registro activo igual (misma sede, tipo y fechas) se omite y se informa: repetir la carga no duplica |
| RN-144 | **Anular.** Un registro no se borra: se anula, con quién y cuándo, y deja de contar. Para corregirlo se anula y se carga de nuevo |
| RN-145 | **Lo ya aprobado no cambia.** Un cierre nuevo rige para solicitudes, aprobaciones y ajustes posteriores (como RN-84 de SPEC-09). El administrador resuelve los préstamos afectados con el ajuste horario o la cancelación que ya existen |
| RN-146 | **Un cierre no perjudica al solicitante.** Si el día pactado de retiro o de devolución pasó a ser no hábil, no hay llamado de atención por demora ni por no retiro (SPEC-13 CS-03) hasta que pase el primer día hábil siguiente |
| RN-147 | **Lectura.** Cualquier usuario autenticado lee el calendario de las dos sedes: no son datos personales (P6.4). Quién cargó cada registro sólo lo ven los administradores |

El plazo máximo de préstamo sigue en días corridos (PRE-07) y la anticipación mínima en horas corridas: este spec no los cambia.

## 3. Modelo

**`dias_no_habiles`**

| Columna | Tipo | Notas |
| --- | --- | --- |
| `id` | `bigint` identity, PK | |
| `tipo` | `tipo_dia_no_habil_enum` | `FERIADO`, `ASUETO`, `CIERRE` |
| `sede` | `sede_enum` | `NULL` = las dos |
| `desde`, `hasta` | `date` | `NOT NULL`, `CHECK (hasta >= desde AND hasta - desde < 60)` |
| `motivo` | `varchar(200)` | `NOT NULL`, no vacío |
| `creado_por_id`, `creado_en` | FK `usuarios.id`, `timestamptz` | |
| `anulado_por_id`, `anulado_en` | FK `usuarios.id`, `timestamptz` | `CHECK (anulado_por_id IS NULL OR anulado_en IS NOT NULL)`. El servicio escribe siempre los dos; la base no lo exige porque las FK a `usuarios` son `ON DELETE SET NULL`: si se borra la cuenta que anuló, el registro sigue anulado sin saber por quién |

Índice parcial por `(desde, hasta)` y único parcial `NULLS NOT DISTINCT` por `(tipo, sede, desde, hasta)`, los dos `WHERE anulado_en IS NULL`. La migración también siembra `atencion.fines_de_semana` y es reversible.

## 4. API pública de `config` (para `loans`)

```python
async def dia_no_habil(db: AsyncSession, sede: SedeEnum, dia: date) -> str | None:
    """Motivo por el que ``dia`` no es hábil en ``sede`` (RN-140), o ``None`` si lo es."""

async def dias_no_habiles(
    db: AsyncSession, sede: SedeEnum, desde: date, hasta: date
) -> dict[date, str]:
    """Todos los días no hábiles del rango, fines de semana incluidos, con su motivo."""

async def siguiente_dia_habil(db: AsyncSession, sede: SedeEnum, dia: date) -> date:
    """Primer día hábil posterior a ``dia`` (RN-146)."""
```

No hacen `commit` ni `flush`.

## 5. Endpoints (`/api/v1/config`)

| Método y ruta | Quién | Qué hace |
| --- | --- | --- |
| `GET /dias-no-habiles?sede=&desde=&hasta=` | Autenticados | Días no hábiles expandidos (`fecha`, `motivo`), para deshabilitarlos en un calendario. Rango de hasta 366 días |
| `GET /dias-no-habiles/registros?anio=` | `ADMIN_LOCAL`, `SUPERADMIN` | Registros del año, con los anulados |
| `POST /dias-no-habiles/registros` | `ADMIN_LOCAL`, `SUPERADMIN` | Carga uno (RN-141, RN-142) → `201` |
| `POST /dias-no-habiles/registros/lote` | `SUPERADMIN` | Carga anual, hasta 60 registros (RN-143) → `201` con creados y omitidos |
| `PATCH /dias-no-habiles/registros/{id}/anulacion` | `ADMIN_LOCAL`, `SUPERADMIN` | Anula (RN-144); si ya estaba anulado, `409 REGISTRO_YA_ANULADO` |

Errores nuevos: `404 REGISTRO_NO_ENCONTRADO`, `409 REGISTRO_DUPLICADO` (alta individual) y `409 REGISTRO_YA_ANULADO`. `422 DIA_NO_HABIL` es de `loans` (CD-01).

## 6. Frontend (`features/config`)

Pantalla "Días no hábiles": lista por año, alta de un cierre y carga anual pegando una lista de líneas `dd/mm motivo`, con vista previa antes de confirmar. El `ADMIN_LOCAL` sólo puede elegir su sede.

## 7. Criterios de aceptación

| ID | Criterio | Cubre |
| --- | --- | --- |
| AC-200 | Un sábado no es hábil; con `atencion.fines_de_semana = true`, sí. Un miércoles sin registros es hábil | RN-140 |
| AC-201 | Un cierre de Ushuaia no afecta a Río Grande; un feriado sin sede afecta a las dos | RN-140, RN-141 |
| AC-202 | Un cierre del lunes al miércoles hace no hábiles los tres días y no el jueves | RN-141 |
| AC-203 | El `ADMIN_LOCAL` carga y anula en su sede; en la otra, para las dos o en lote: `403`. Docente y estudiante: `403` | RN-142 |
| AC-204 | Repetir la carga anual no duplica y devuelve los omitidos; con una línea inválida no se guarda ninguna | RN-143 |
| AC-205 | Anular devuelve el día a hábil y conserva la fila con quién y cuándo; anular dos veces: `409` | RN-144 |
| AC-206 | `siguiente_dia_habil` de un viernes con feriado el lunes devuelve el martes | RN-146 |
| AC-207 | Un estudiante lee los días no hábiles de las dos sedes sin ver quién los cargó; sin sesión, `401` | RN-147 |
| AC-208 | Migración: upgrade → downgrade → upgrade y esquema igual a los modelos | §3 |

**Casos de borde.** EC-84: dos registros activos cubren el mismo día (feriado y paro): sigue no hábil hasta anular los dos. EC-85: se carga un cierre para hoy: no toca las entregas ya hechas. EC-86: un cierre con préstamos aprobados adentro: se guarda igual (RN-145).

**NFR-37:** cada función de §4 hace a lo sumo dos consultas, cualquiera sea el rango.

## 8. Decisiones y preguntas

| ID | Pregunta | Decisión |
| --- | --- | --- |
| D-01 | ¿Dónde vive el calendario? | En `config`, como pidió el Perfil 3. En `loans` no lo podría leer `spaces` sin depender de él |
| D-02 | ¿Una tabla o dos (feriados y cierres)? | Una, con tipo: la consulta es la misma |
| D-03 | ¿Los feriados se traen de una API? | No: agrega una dependencia externa y los asuetos de la universidad igual se cargan a mano |
| D-04 | ¿Puede el administrador saltarse la regla al ajustar un horario? | No: si el laboratorio abre ese día, se anula el registro |
| D-05 | ¿`spaces` usa el mismo calendario? | No en esta versión: tiene sus bloqueos (GLO-04). Se propone al Perfil 4 (CD-02) para no cargar dos veces cada cierre |

Para la referente (Q-01): ¿los asuetos y licencias valen siempre para las dos sedes? Por defecto, se elige la sede en cada carga.

## 9. Coordinación

| ID | Para | Pedido |
| --- | --- | --- |
| CD-01 | Perfil 3 (`loans`) | Versión nueva de SPEC-05: RN-L04 suma que retiro y devolución caigan en días hábiles de la sede, en `crear_orden` y en `_validar_ajuste_horario`, con `422 DIA_NO_HABIL` (`campo`, `fecha`, motivo). También al aprobar sin ajuste, porque el cierre pudo cargarse después del pedido. El formulario deshabilita esos días. RN-146 en la demora y en el no retiro (PRE-08) |
| CD-02 | Perfil 4 (`spaces`) | Evaluar que la disponibilidad lea `dias_no_habiles` (D-05). No bloquea |

## 10. Historial de cambios

| Versión | Fecha | Autor | Cambio |
| --- | --- | --- | --- |
| 1.0.1 | 2026-12-24 | Perfil 1 | **Aprobado.** §3: el `CHECK` de la anulación admite `anulado_en` sin `anulado_por_id` (PD-05 del plan) |
| 1.0.0 | 2026-12-22 | Perfil 1 | **Aprobado** con las decisiones de §8 |
| 0.1.0 | 2026-12-22 | Perfil 1 (con asistencia de IA) | Borrador inicial a partir de las respuestas de la referente |
