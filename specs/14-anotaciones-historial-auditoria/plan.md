# PLAN-14 — Plan técnico de implementación de SPEC-14

| Campo | Valor |
| --- | --- |
| **Spec** | `specs/14-anotaciones-historial-auditoria/spec.md` (v1.0.0, `APROBADO` el 2026-12-15, ADR-032) |
| **Estado del plan** | `APROBADO` — v1.0.0, 2026-12-15 por el Perfil 1. Sin iniciar |
| **Perfil** | 1 |
| **Entrega** | Fase A (notas, GLO-05) y Fase C (auditoría, USR-08), cada una con un PR de backend y uno de frontend. Fase B (USR-06, USR-07): verificación y pedidos, sin código, en el PR de Docs de cada cierre (D-01, D-12) |

---

## 1. Punto de partida (`develop` al 2026-12-15: backend `caa16d3`, frontend `23c320c`)

| Elemento | Situación | Impacto en el plan |
| --- | --- | --- |
| Módulos del backend | `app/modules/<dominio>/` con `models.py`, `schemas.py`, `router.py`, `service.py`; routers registrados a mano en `app/main.py`; modelos importados en `alembic/env.py` | Módulos nuevos `notes` (A) y `audit` (C), con la misma estructura. `notes` suma su línea en `alembic/env.py`; `audit` no tiene modelos |
| Migraciones | Cabeza en `develop`: `0025_notifications_correo`. En revisión: `0023` (SPEC-12, backend PR #57), `0024` y `0026` (SPEC-13, PR #58 y #59) | `0027_notes_init` (A) y `0028_audit_parametro` (C), con `down_revision` igual a la cabeza de `develop` al abrir cada PR. Si los PR de SPEC-12 y SPEC-13 no se mergearon todavía, la rama sale de `feat/delegacion` y el PR se apila (como #58 y #59) |
| Jurisdicción | `puede_ver_sede`, `sede_para_alta`, `require_roles` en `app/core/deps.py` | Las notas del equipo y la auditoría los usan sin cambios |
| Datos públicos | `users.service.datos_publicos_por_ids` | Autor de cada nota y actor de cada movimiento |
| Historial de `users` y `config` | `usuarios_historial_estado`, `usuarios_historial_cambios`, `parametros_globales_historial` (con actor y fecha) | Fuentes del Perfil 1 de la auditoría (C), cada una con su función `movimientos` en su módulo |
| Historial de SPEC-13 | `llamados_atencion`, `faltas`, `delegaciones_superadmin` (en los PR #58 y #59) | Fuentes `SANCION` y `DELEGACION`; la Fase C las suma si esos PR ya están en la base de la rama, y si no, en un PR chico después |
| `loans` y `spaces` | Sin función `movimientos` | `CH-04…CH-06`; `audit` las descubre con `getattr` y si falta la lista en `fuentes_pendientes` (RN-134) |
| Bloqueo optimista | `config.actualizar` con `version` y `409 CONFLICTO_VERSION` | Mismo patrón en las notas (RN-124) |
| Frontend | Pantallas `notes` y `admin-dashboard` en `App.tsx` sin página; `features/<dominio>/{components,pages,services,types}`; lógica que se prueba en módulos puros con su test | `features/notes` y `features/audit`; `admin-dashboard` se renombra "Auditoría" (D-11) |
| Tests | `tests/<modulo>/` con fixtures de `tests/conftest.py`; `tests/test_migraciones.py` recorre todas las revisiones y compara el esquema | `tests/notes/` y `tests/audit/`; las migraciones nuevas sin test propio |

---

## 2. Ramas y orden de entrega

| PR | Rama | Base | Contenido | Depende de |
| --- | --- | --- | --- | --- |
| 1 | backend `feat/notas` | `develop` (o `feat/delegacion`, ver §1) | Fase A: módulo `notes`, migración `0027` | — |
| 2 | frontend `feat/notas` | `develop` | Pantalla "Anotaciones" | PR 1 |
| 3 | backend `feat/auditoria` | `develop` | Fase C: `app/core/auditoria.py`, módulo `audit`, funciones `movimientos` de `users` y `config`, migración `0028` | Para `SANCION` y `DELEGACION`: SPEC-13 en la base |
| 4 | frontend `feat/auditoria` | `develop` | Pantalla "Auditoría" | PR 3 |
| — | Docs | `main` | Fase B: verificación de §5.1, trazabilidad y pedidos `CH-01…CH-07` en `docs/coordinacion.md` (o `MEMORY.md` §5) | — |

La Fase B y la A pueden ir en paralelo. La C arranca después de la A para no pelear por el número de migración.

---

## 3. Dependencias nuevas

Ninguna. El CSV de la auditoría usa el módulo `csv` de la biblioteca estándar.

---

## 4. Fase A — Notas (backend `feat/notas`, GLO-05)

### 4.1 Modelo y migración `0027_notes_init`

- `app/modules/notes/enums.py`: `VisibilidadNota(StrEnum)` con `PERSONAL` y `EQUIPO`, persistido como `nota_visibilidad_enum` (valores en mayúsculas, como `core`).
- `app/modules/notes/models.py`: `Nota` según spec §4.2. `etiquetas` como `ARRAY(String(30))` con `server_default '{}'`. `CHECK` con nombres cortos (la `NAMING_CONVENTION` los prefija): `titulo_no_vacio`, `contenido_no_vacio`, `etiquetas_maximo`, `sede_solo_equipo`, `archivo_coherente`. Índices `ix_notas_autor_id_archivada_en`, `ix_notas_visibilidad_sede_archivada_en` y GIN `ix_notas_etiquetas`.
- Migración con los `CHECK` en SQL directo (DT-26) y el enum creado y borrado por la migración; `sede_enum` ya existe (`create_type=False`).
- `alembic/env.py`: `from app.modules.notes import models as _notes_models`.

### 4.2 Servicio `notes/service.py`

| Función | Qué hace | Reglas |
| --- | --- | --- |
| `_normalizar_etiquetas(lista)` | Minúsculas, sin `#` ni espacios en los extremos, sin repetir, conservando el orden | RN-121 |
| `_condicion_visible(actor)` | `autor_id = actor.id` o (`EQUIPO` y (`SUPERADMIN` o `sede` nula o `sede = actor.sede`)) | RN-122 |
| `listar(db, actor, filtros)` | Con `_condicion_visible`, `q` (`ILIKE` en título y contenido, escapando `%` y `_` como `users`), etiqueta (`etiquetas @> ARRAY[...]`), visibilidad, `mias`, archivadas; total y página; autores con `datos_publicos_por_ids` | RN-122, A3 |
| `crear(db, actor, datos)` | Sede con `sede_para_alta` sólo si es `EQUIPO` (D-06); `SUPERADMIN` puede mandar `null` para "Ambas sedes" | RN-123 |
| `obtener(db, actor, id)` | `404 NOTA_NO_ENCONTRADA` si no es visible | RN-126 |
| `editar(db, actor, id, datos)` | Bloquea la fila (`FOR UPDATE`); sólo el autor (si la ve y no es suya: `403`; si no la ve: `404`); compara `version` y la incrementa | RN-124 |
| `archivar(db, actor, id, archivar: bool)` | Autor, o `SUPERADMIN` en una nota del equipo (D-04) | RN-125 |
| `etiquetas_visibles(db, actor)` | `unnest(etiquetas)` agrupado, sobre las visibles y no archivadas, las 50 más usadas | A4 |

### 4.3 Esquemas y router

- `schemas.py`: `NotaCreate` y `NotaUpdate` (con `version`) con `_INPUT_CONFIG`; `NotaResponse` (con `autor: PersonaPublica`, `puede_editar` calculado para el actor); `PaginaNotas`; `EtiquetaCantidad`.
- `router.py` montado en `main.py` con `prefix="/api/v1/notes"` y `tags=["Anotaciones"]`; todas las rutas con `require_roles(ADMIN_LOCAL, SUPERADMIN)` (RN-120).

### 4.4 Tests (`tests/notes/test_notas.py`)

AC-169…AC-178, anotados con `# AC-NN`. La concurrencia de RN-124 se prueba con dos `PATCH` en paralelo con la misma versión (uno `200`, otro `409`). AC-179 lo cubre `tests/test_migraciones.py`.

---

## 5. Fase B — Verificación de USR-06 y USR-07

| Paso | Cómo |
| --- | --- |
| Recorrido | En el navegador integrado, contra `develop`, con un estudiante y un docente de cada sede (cuentas de prueba locales, sin contraseñas conocidas): cada fila de spec §5.1 |
| Evidencia | Archivo y línea de `MisSolicitudesPage.tsx`, `MisReservas.tsx` y los endpoints que cumplen cada punto, en `tasks.md` |
| Pedidos | Lo que falte, como `CH-01…CH-03` en el registro de coordinación, con el texto de spec §12 |
| Trazabilidad | Spec §13 con los tests de SPEC-05 y SPEC-08 que cubren cada punto |

---

## 6. Fase C — Auditoría (backend `feat/auditoria`, USR-08)

### 6.1 Contrato en `app/core/auditoria.py`

```python
class TipoMovimiento(StrEnum):
    CUENTA_ESTADO, CUENTA_EDICION, SANCION, DELEGACION, PARAMETRO, ORDEN, ENTREGA, RESERVA, BLOQUEO

@dataclass(frozen=True, slots=True)
class Movimiento:
    fecha: datetime
    tipo: TipoMovimiento
    sede: SedeEnum | None
    actor_id: int | None          # None = "Sistema"
    afectado: str                 # "Lucía Pérez", "Orden N° 42", "prestamo.general.max_dias"
    resumen: str                  # sin datos personales (RN-133)
    referencia: tuple[str, int] | None
    clave_orden: int              # id de la fila de origen, para el cursor (D-09, EC-79)

FuenteMovimientos = Callable[..., Awaitable[list[Movimiento]]]  # firma de spec §6.2
```

### 6.2 Fuentes del Perfil 1

| Módulo | Función | Lee | Notas |
| --- | --- | --- | --- |
| `users` | `movimientos_de_cuentas` | `usuarios_historial_estado`, `usuarios_historial_cambios` | Sede: la actual del afectado (Q-04: las tablas no guardan la del momento). Edición: nombres de campos, nunca valores de `email`, `telefono` ni `dni` (RN-133) |
| `users` | `movimientos_de_sanciones` | `llamados_atencion`, `faltas`, historial con `origen` | Sólo si SPEC-13 Fase A está en la base de la rama |
| `users` | `movimientos_de_delegaciones` | `delegaciones_superadmin` | Sin sede: sólo `SUPERADMIN` (RN-130). Sólo con SPEC-13 Fase B en la base |
| `config` | `movimientos` | `parametros_globales_historial` | Sin sede: sólo `SUPERADMIN` |

Cada función filtra por rango, sedes, persona y cursor en su consulta y devuelve a lo sumo `limite` filas (NFR-33).

### 6.3 Módulo `audit`

| Archivo | Contenido |
| --- | --- |
| `audit/fuentes.py` | Lista de fuentes: las del Perfil 1 importadas directamente; las de `loans` y `spaces` buscadas con `getattr(modulo.service, "movimientos", None)` y, si faltan, anotadas como pendientes (RN-134) |
| `audit/service.py` | `consultar(db, actor, filtros)`: valida el rango contra `auditoria.max_dias_consulta` (`422 RANGO_INVALIDO`); resuelve sedes con `resolver_alcance_sede`; excluye las fuentes sin sede para el `ADMIN_LOCAL`; pide `limite + 1` a cada fuente, une, ordena por `(fecha, tipo, clave_orden)` descendente, corta y arma el cursor `siguiente`; completa los nombres de los actores con `datos_publicos_por_ids` |
| `audit/csv.py` | Recorre `consultar` página por página hasta 10 000 filas y escribe UTF-8 con BOM (RN-136) |
| `audit/schemas.py`, `audit/router.py` | `MovimientoResponse`, `PaginaMovimientos` (`items`, `siguiente`, `fuentes_pendientes`); rutas `GET /movimientos` y `GET /movimientos.csv` (`StreamingResponse`), sólo administradores; montado con `prefix="/api/v1/audit"` y `tags=["Auditoría"]` |

El cursor es un texto opaco en base64 con `fecha|tipo|clave_orden`; cada fuente recibe `antes_de` (la fecha) y el servicio descarta los repetidos con la misma fecha.

### 6.4 Migración `0028_audit_parametro`

Siembra `auditoria.max_dias_consulta` (`ENTERO`, 90, 1–366, "días") con copia congelada, la suma a `config/seed.py` y a `tests/config/test_semilla.py`. Sin tablas.

### 6.5 Tests (`tests/audit/test_movimientos.py`)

AC-181…AC-188. Las fuentes ausentes se prueban con `monkeypatch` sobre `audit.fuentes` (AC-186). El cursor con varios movimientos con la misma fecha, fijando `created_at` a mano (AC-184). AC-188 sólo si SPEC-13 está en la base de la rama; si no, queda para el PR siguiente.

---

## 7. Frontend

### 7.1 Fase A (`feat/notas`)

| Archivo | Cambio |
| --- | --- |
| `features/notes/types/index.ts` | DTO espejo de §4.3 |
| `features/notes/services/notasApi.ts` | Las siete llamadas |
| `features/notes/services/notas.ts` (+ test) | Normalización de etiquetas (la misma que el backend), validación del formulario, extracto del contenido, texto de visibilidad |
| `features/notes/components/NotaTarjeta.tsx`, `NotaFormulario.tsx` | Tarjeta y formulario con el aviso de RN-128 |
| `features/notes/pages/NotasPage.tsx` | Lista, filtros, chips de etiquetas, archivadas y manejo de `409` |
| `App.tsx` | `notes` → `NotasPage` |

### 7.2 Fase C (`feat/auditoria`)

| Archivo | Cambio |
| --- | --- |
| `features/audit/services/auditApi.ts` y `auditoria.ts` (+ test) | Llamadas, armado de filtros y rango por defecto en la zona del laboratorio (`src/lib/fechas.ts`), etiquetas de cada tipo |
| `features/audit/pages/AuditoriaPage.tsx` | Filtros, tabla, "Cargar más", "Exportar CSV" (descarga con `apiRequest` y `responseType: "blob"`), aviso de fuentes pendientes |
| `App.tsx` y el menú | `admin-dashboard` → `AuditoriaPage`, título "Auditoría", subtítulo "Movimientos del sistema" (D-11) |

---

## 8. Verificación por PR

| PR | Comandos | Además |
| --- | --- | --- |
| Backend A y C | `pytest -q`; `alembic heads` con una sola cabeza; `upgrade → downgrade → upgrade` sobre la base de desarrollo | Trazabilidad de spec §13 en la descripción |
| Frontend A y C | `npm run typecheck`, `npm run build`, `npm test` | Recorrido en el navegador integrado: AC-189 (dos administradores de sedes distintas y un `SUPERADMIN`) y AC-190 |

---

## 9. Documentación y coordinación

| Momento | Qué |
| --- | --- |
| Al aprobar el spec | ADR-032 y estado del Perfil 1 (`MEMORY.md` o `docs/decisiones.md`, según la reorganización en curso), `AGENTS.md` §3 y `docs/perfiles.md` §4 |
| Con la Fase B | Pedidos `CH-01…CH-07` y preguntas Q-01…Q-03 para el próximo correo a la referente |
| Con el PR 3 | `docs/perfiles.md` §5: contrato `movimientos` publicado para los Perfiles 3 y 4 (`CH-04…CH-06`) |
| Al cerrar cada fase | Tareas al día, estado del spec, bitácora |

---

## 10. Riesgos

| Riesgo | Mitigación |
| --- | --- |
| Los PR de SPEC-12 y SPEC-13 siguen sin mergear y las migraciones nuevas se apilan sobre ellos | Ramas apiladas como #58 y #59; `down_revision` se ajusta al abrir el PR |
| La consulta de la auditoría sobre varias fuentes es lenta | Cada fuente filtra por rango y devuelve a lo sumo `limite + 1`; rango máximo de 90 días; índices por `created_at` existentes (se verifican con `EXPLAIN` al implementar; si falta uno, va en la `0028`) |
| `loans` y `spaces` no exponen `movimientos` antes de la mesa | El panel funciona con las fuentes del Perfil 1 y lo dice (RN-134); USR-08 queda parcial y documentado |
| La reorganización de `MEMORY.md` en curso choca con los cambios de este spec | El estado de SPEC-14 se registra cuando esa reorganización esté mergeada |

---

## 11. Historial

| Versión | Fecha | Autor | Cambio |
| --- | --- | --- | --- |
| 1.0.0 | 2026-12-15 | Perfil 1 (con asistencia de IA) | Plan inicial sobre el spec v1.0.0; aprobado por el Perfil 1 el mismo día |
