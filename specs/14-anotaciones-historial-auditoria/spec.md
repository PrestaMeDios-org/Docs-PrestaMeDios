# SPEC-14 — Anotaciones privadas, historial del usuario y auditoría global

| Campo | Valor |
| --- | --- |
| **ID** | SPEC-14 |
| **Perfil responsable** | Perfil 1 — Identidad, Usuarios e Historiales, Permisos, Configuración Global y Despliegue |
| **Estado** | `APROBADO` — 2026-12-15 por el Perfil 1, con las recomendaciones de §11.3 (D-01…D-12; ADR-032). Las preguntas de §11.1 (Q-01…Q-03) esperan a la referente y las de §11.2 (Q-04…Q-06) al equipo; no bloquean: rigen los valores por defecto |
| **Versión** | 1.0.1 |
| **Requisitos cubiertos** | **GLO-05** (anotaciones privadas e internas) · **USR-06** (panel de solicitudes) · **USR-07** (historial de actividad) · **USR-08** (logs de auditoría global) |
| **Responde a** | ADR-018 (el Perfil 1 asume USR-06…09 y GLO-05) · §5 de `docs/perfiles.md` ("Historial y panel del usuario": `loans` y `spaces` exponen funciones de lectura) · pantallas `notes` ("Anotaciones") y `admin-dashboard` ("Historial de Solicitudes") del frontend, hoy vacías |
| **Depende de** | SPEC-01 y SPEC-02 (roles, jurisdicción), SPEC-03 (`datos_publicos_por_ids`), SPEC-13 (sanciones y delegación, en revisión: backend PR #58 y #59) para dos fuentes de la auditoría. SPEC-05 (`loans`) y SPEC-08 (`spaces`) para USR-06 y USR-07 y para dos fuentes de la auditoría |
| **Módulos afectados** | Backend: módulo nuevo `notes` (Fase A) y módulo nuevo `audit` (Fase C), los dos del Perfil 1; `users` y `config` exponen sus eventos (Fase C). Migración `0027` (Fase A) · Frontend: `features/notes` (pantalla `notes`) y `features/audit` (pantalla `admin-dashboard`) |
| **Módulos ajenos** | No se modifica ninguno. Lo que necesitan `loans` (Perfil 3) y `spaces` (Perfil 4) va como coordinación (§12, `CH-01…`) |
| **Constitución** | v1.1.0 |
| **Plan y tareas** | `specs/14-anotaciones-historial-auditoria/plan.md` y `tasks.md` |

> **Regla SDD:** spec `APROBADO`. Un cambio de alcance o de contrato se propone como versión nueva y vuelve a aprobarse. Si una respuesta de la referente cambia una regla (no sólo un valor por defecto), se hace una versión nueva.

> **Numeración:** el 07 está reservado para `assistant` (Perfil 5); el 08 al 13 ya existen, así que este spec es el 14. Sigue la numeración del dominio de identidad (SPEC-01, 02, 03, 09, 12 y 13): `AC-169…`, `RN-120…`, `EC-75…`, `NFR-33…`. Decisiones `D-01…` y preguntas `Q-01…` propias. La coordinación usa `CH-01…`. La migración es la `0027`, después de la `0026` de SPEC-13 Fase B.

---

## 0. Resumen ejecutivo

Los cuatro requisitos que le quedan al Perfil 1, en tres fases independientes:

- **Fase A — Anotaciones (GLO-05).** Un panel de notas para administradores, con título, contenido y etiquetas. Cada nota es **personal** (sólo la ve su autor) o **del equipo** (la ven los administradores con jurisdicción sobre su sede). Es todo nuevo y todo del Perfil 1: módulo `notes`, migración `0027` y la pantalla "Anotaciones", que hoy dice "pendiente de implementación".
- **Fase B — Panel e historial del usuario (USR-06, USR-07).** **Ya existen** en `develop`, construidos por los Perfiles 3 y 4: "Mis solicitudes" (`MisSolicitudesPage`, pestañas de equipos y espacios) lista las órdenes y reservas propias con su estado y su fecha de devolución, y permite cancelar. Esta fase **no agrega código**: verifica cada punto del ERS contra `develop`, deja la trazabilidad y pide a esos perfiles lo que falte (§7, `CH-01…CH-03`). Duplicar el panel en `users` contradice P3 (un módulo por dominio).
- **Fase C — Auditoría global (USR-08).** Un registro de movimientos para administradores, en la pantalla "Historial de Solicitudes": quién hizo qué y cuándo en órdenes, reservas, cuentas, sanciones, delegaciones y parámetros, filtrable por sede, tipo, fecha y persona. Lo arma un módulo nuevo `audit` que **lee** de las funciones públicas de cada módulo, sin tocar sus tablas. `users` y `config` (Perfil 1) ya guardan su historial; `loans` guarda las transiciones de las órdenes, pero no expone una función para leerlas, y `spaces` no guarda el historial de las reservas (`CH-04`, `CH-05`).

Cada fase con código es un PR de backend y uno de frontend. Ninguna depende de otra: la A se puede hacer ya, y la C arranca con las fuentes del Perfil 1 y suma las de `loans` y `spaces` cuando existan sus funciones.

---

## 1. Alcance

### 1.1 Dentro del alcance

| # | Capacidad | Requisito | Fase |
| --- | --- | --- | --- |
| A1 | Crear, editar y archivar notas con título, contenido y etiquetas | GLO-05 | A |
| A2 | Visibilidad personal o del equipo, con aislamiento de sede | GLO-05, P6 | A |
| A3 | Buscar y filtrar notas por texto, etiqueta, visibilidad y autor | GLO-05 | A |
| A4 | Sugerencia de etiquetas ya usadas | GLO-05 | A |
| B1 | Verificación de USR-06 y USR-07 contra `develop` y trazabilidad | USR-06, USR-07 | B |
| B2 | Pedidos a los Perfiles 3 y 4 para lo que falte | USR-06, USR-07 | B |
| C1 | Registro unificado de movimientos para administradores, en orden cronológico inverso | USR-08 | C |
| C2 | Filtros por sede, tipo de movimiento, rango de fechas y persona (actor o afectado) | USR-08 | C |
| C3 | Fuentes del Perfil 1: estados y ediciones de cuentas, sanciones, delegaciones y parámetros | USR-08 | C |
| C4 | Fuentes de otros perfiles: transiciones de órdenes y entregas (`loans`), reservas (`spaces`), cuando expongan sus funciones | USR-08 | C |
| C5 | Exportar el resultado filtrado a CSV | USR-08 | C (D-10) |

### 1.2 Fuera del alcance

| Tema | Dónde va |
| --- | --- |
| Cambiar "Mis solicitudes" o la cancelación de órdenes y reservas | Perfiles 3 y 4 (`CH-01…CH-03`) |
| Una tabla central de eventos a la que escriban todos los módulos | Descartado (D-07): obliga a cambiar todos los módulos y duplica lo que ya guardan |
| Auditoría de lecturas ("quién vio qué") | No lo pide el ERS; P6 no lo exige |
| Notas con adjuntos, menciones o recordatorios | No los pide el ERS |
| Notas para estudiantes o docentes | GLO-05 es sólo para administradores |
| Retención o purga automática de la auditoría | Las fuentes ya conservan su historial; si hace falta, spec aparte (Q-05) |

---

## 2. Estado actual

### 2.1 Verificado en `develop` (backend `caa16d3`, frontend `23c320c`; 2026-12-15)

| Tema | Estado |
| --- | --- |
| Pantalla "Anotaciones" | `notes` en `App.tsx`, sólo para administradores (`SOLO_ADMIN`), sin página: muestra "Módulo \"notes\" — pendiente de implementación" |
| Pantalla "Historial de Solicitudes" | `admin-dashboard` ("Registro completo de préstamos"), sólo para administradores, sin página |
| USR-06 en `loans` | `GET /loans/ordenes/mias` (filtro por estado, paginado, sólo estudiantes y docentes, P6); `MisSolicitudesPage` con pestañas "Equipos" y "Espacios", estado de cada orden y cancelación de una orden pendiente (CU-L03) |
| USR-06 en `spaces` | `GET /spaces/reservas` devuelve sólo las propias a estudiantes y docentes (RES-03); `MisReservas` dentro de la pestaña "Espacios"; el dueño cancela con `PATCH /reservas/{id}/estado` |
| USR-07 | Las mismas listas incluyen las órdenes y reservas terminadas; no hay una vista separada de "equipos utilizados" (líneas devueltas) |
| Historial de `users` | `usuarios_historial_estado` (transiciones, motivo, actor, y desde SPEC-13 `origen`) y `usuarios_historial_cambios` (ediciones con `{campo: [antes, después]}`, sin contraseñas) |
| Historial de `config` | `parametros_globales_historial` (valor anterior y nuevo, actor, motivo) |
| Historial de `loans` | `ordenes_historial_estado` (transición de la orden, motivo, actor); entregas y devoluciones en `detalles_prestamo.entregado_en` y `devuelto_en`. No hay función pública que lo lea para otro módulo |
| Historial de `spaces` | `reservas_espacios` guarda el estado actual y `created_at`, sin transiciones ni actor; `bloqueos_espacios` guarda alta y reversión (`revertido_por`) |
| SPEC-13 (en revisión) | `llamados_atencion`, `faltas` y `delegaciones_superadmin` con fecha y actor |

### 2.2 Brechas

| ID | Brecha | Requisito |
| --- | --- | --- |
| G-1 | No hay notas internas | GLO-05 |
| G-2 | Nadie verificó USR-06 y USR-07 contra el ERS ni dejó su trazabilidad | USR-06, USR-07 |
| G-3 | Un administrador no tiene dónde ver los movimientos del sistema juntos; cada historial está en su módulo y el de `spaces` no existe | USR-08 |

---

## 3. Actores

| Actor | Fase A | Fase C |
| --- | --- | --- |
| `SUPERADMIN` | Notas personales y del equipo de cualquier sede o de ambas; archiva notas del equipo ajenas (D-04) | Todos los movimientos de ambas sedes, más parámetros y delegaciones |
| `ADMIN_LOCAL` | Notas personales y del equipo de su sede | Movimientos de su sede |
| `ESTUDIANTE`, `DOCENTE` | — | — (su historial es USR-07, Fase B) |

Un Superadministrador por delegación (SPEC-13) actúa como `SUPERADMIN` en las dos fases.

---

## 4. Fase A — Anotaciones privadas e internas (GLO-05)

### 4.1 Reglas de negocio

- **RN-120 (quién).** Sólo `ADMIN_LOCAL` y `SUPERADMIN`. El resto recibe `403 PERMISO_INSUFICIENTE`.
- **RN-121 (contenido).** Título obligatorio (1–150 caracteres), contenido obligatorio (1–5000, texto plano, sin HTML) y de 0 a 10 etiquetas. Una etiqueta tiene 1–30 caracteres; se guarda en minúsculas, sin espacios en los extremos ni `#` inicial, y sin repetir dentro de la nota.
- **RN-122 (visibilidad).** `PERSONAL`: la ve y la edita sólo su autor; nadie más, ni el `SUPERADMIN` (D-03). `EQUIPO`: la ven los administradores con jurisdicción sobre su `sede` (`puede_ver_sede`); con `sede` nula ("Ambas sedes") la ven todos los administradores.
- **RN-123 (sede de una nota del equipo).** La de un `ADMIN_LOCAL` es siempre su sede (`sede_para_alta`, sin poder elegir otra). Un `SUPERADMIN` elige una sede o "Ambas sedes". Una nota personal no tiene sede.
- **RN-124 (editar).** Sólo el autor edita título, contenido, etiquetas y visibilidad. Pasar de `EQUIPO` a `PERSONAL` la oculta al resto en el acto. Bloqueo optimista con `version` (como `config`, RN-21): una edición con versión vieja responde `409 CONFLICTO_VERSION` (D-05).
- **RN-125 (archivar).** No hay borrado físico (P7): archivar guarda `archivada_en` y `archivada_por_id` y la saca de la lista por defecto; se puede desarchivar. Archiva el autor; un `SUPERADMIN` también archiva una nota del equipo ajena (moderación, D-04). Archivar una personal ajena responde `404`.
- **RN-126 (no encontrada).** Una nota que el actor no puede ver responde `404 NOTA_NO_ENCONTRADA`, nunca `403` (P6, como el resto del sistema).
- **RN-127 (autor que se va).** Si el autor deja de estar `ACTIVO` o pierde el rol de administrador, sus notas del equipo siguen visibles con su nombre, y las personales quedan inaccesibles para todos (Q-03).
- **RN-128 (datos personales).** El formulario avisa que no se carguen DNI, teléfonos ni datos de salud (P6). El sistema no los detecta.

### 4.2 Modelo y migración `0027_notes_init`

**`notas`**

| Columna | Tipo | Notas |
| --- | --- | --- |
| `id` | `bigint` identity, PK | |
| `autor_id` | FK `usuarios.id` | `NOT NULL`, `ON DELETE RESTRICT` |
| `titulo` | `varchar(150)` | `CHECK (length(btrim(titulo)) > 0)` |
| `contenido` | `varchar(5000)` | `CHECK (length(btrim(contenido)) > 0)` |
| `etiquetas` | `varchar(30)[]` | `NOT NULL DEFAULT '{}'`, `CHECK (cardinality(etiquetas) <= 10)`; índice GIN |
| `visibilidad` | `nota_visibilidad_enum` (`PERSONAL`, `EQUIPO`) | `NOT NULL` |
| `sede` | `sede_enum` | `NULL` = ambas; `CHECK (visibilidad = 'EQUIPO' OR sede IS NULL)` |
| `version` | `integer` | `NOT NULL DEFAULT 1` (RN-124) |
| `archivada_en`, `archivada_por_id` | | Los dos o ninguno (`CHECK`) |
| `creada_en`, `actualizada_en` | `timestamptz` | `DEFAULT now()` |

Índices: `(autor_id, archivada_en)` para "mis notas" y `(visibilidad, sede, archivada_en)` para las del equipo. La migración es reversible.

### 4.3 Endpoints (`/api/v1/notes`)

| Método y ruta | Qué hace |
| --- | --- |
| `GET /notas?q=&etiqueta=&visibilidad=&mias=&archivadas=&limit=&offset=` | Notas visibles para el actor (RN-122), las más recientes primero, con el autor (`datos_publicos_por_ids`) y el total |
| `POST /notas` | Crea (`{titulo, contenido, etiquetas, visibilidad, sede?}`) → `201` |
| `GET /notas/{id}` | Detalle |
| `PATCH /notas/{id}` | Edita (sólo el autor) con `version` (RN-124) |
| `POST /notas/{id}/archivo` y `DELETE /notas/{id}/archivo` | Archiva y desarchiva (RN-125) |
| `GET /etiquetas` | Etiquetas usadas en las notas visibles, con su cantidad, para el autocompletado (A4) |

### 4.4 Frontend (`features/notes`, pantalla "Anotaciones")

- Lista en tarjetas con título, primeras líneas, etiquetas, autor, fecha y un ícono para "Del equipo" y "Personal".
- Barra de búsqueda, chips de etiquetas (las más usadas), filtro "Mías / Del equipo / Todas" y "Ver archivadas".
- Formulario con título, contenido, etiquetas con autocompletado, visibilidad y sede (sólo `SUPERADMIN` en una nota del equipo), y el aviso de RN-128.
- Si la edición choca con otra (`409 CONFLICTO_VERSION`), se avisa y se recarga la nota sin perder el texto escrito.

---

## 5. Fase B — Panel de solicitudes e historial del usuario (USR-06, USR-07)

### 5.1 Verificación contra el ERS

Cada punto se verifica con un recorrido en `develop` (estudiante y docente de cada sede) y se anota en `tasks.md` con el archivo y la línea que lo cumple.

| Punto del ERS | Dónde está hoy | Resultado esperado |
| --- | --- | --- |
| USR-06: ver las peticiones por estado (pendientes, aprobadas, rechazadas) | `MisSolicitudesPage` (`loans`), `MisReservas` (`spaces`) | Cubierto; verificar los filtros por estado en las dos pestañas |
| USR-06: ver las fechas límite de devolución | `MisSolicitudesPage` | Verificar que se ve la devolución pactada de cada línea |
| USR-06: cancelar solicitudes en curso | `loans`: cancela sólo las `pendiente` (CU-L03); `spaces`: el dueño cancela | Q-01: ¿"en curso" incluye una orden aprobada que todavía no se retiró? Si sí, `CH-01` |
| USR-07: consultar los equipos utilizados | `MisSolicitudesPage` muestra órdenes, no líneas devueltas | Q-02 y `CH-02`: una vista o filtro de "equipos que usé" (líneas entregadas o devueltas) |
| USR-07: consultar las aulas reservadas | `MisReservas` | Verificar que incluye las reservas pasadas (finalizadas o usadas) y no sólo las futuras; si no, `CH-03` |

### 5.2 Reglas

- **RN-129 (sin duplicar).** El Perfil 1 no construye un segundo panel de solicitudes en `users`. USR-06 y USR-07 quedan cubiertos por "Mis solicitudes" (Perfiles 3 y 4) más lo que resulte de `CH-01…CH-03`. La trazabilidad se registra en §13 de este spec y en SPEC-05 y SPEC-08.

---

## 6. Fase C — Auditoría global (USR-08)

### 6.1 Reglas de negocio

- **RN-130 (quién).** Sólo administradores. `ADMIN_LOCAL`: movimientos de su sede. `SUPERADMIN`: de ambas o de la que filtre. Los movimientos sin sede (parámetros globales, delegaciones, cuentas de Superadministradores) los ve sólo el `SUPERADMIN`.
- **RN-131 (qué es un movimiento).** Un registro de sólo lectura con: `fecha`, `tipo` (§6.2), `sede` (o nula), `actor` (quién lo hizo: nombre y apellido, o "Sistema"), `afectado` (a quién o a qué: persona, orden, reserva, parámetro), `resumen` en texto legible y `referencia` (`{modulo, id}`) para abrir el recurso desde el panel cuando el actor tenga permiso.
- **RN-132 (fuentes, sin tabla nueva).** El módulo `audit` no guarda eventos: en cada consulta pide los movimientos a una función pública de cada fuente, con los mismos filtros, y los une ordenados por fecha. Cada fuente filtra por sede y fecha en su propia consulta (D-07, D-08).
- **RN-133 (privacidad).** El `resumen` nunca incluye DNI, email, teléfono ni contraseñas; de una edición de cuenta muestra qué campos cambiaron, no los valores de los datos de contacto (P6). Los motivos de sanciones se muestran, porque son datos administrativos que el actor ya puede ver en la ficha.
- **RN-134 (fuente que falta).** Si una fuente de otro perfil todavía no expone su función, el panel funciona con las demás y avisa "Sin datos de préstamos todavía" (o de reservas), igual que `notifications` con `DependenciaPendiente` (SPEC-06 §6.4.5).
- **RN-135 (paginación y rango).** Rango obligatorio de a lo sumo `auditoria.max_dias_consulta` días (90, GLO-03; la clave se siembra en la migración de la Fase C, `0028`, sin tablas nuevas) y página de 50 (hasta 200). El total no se calcula sobre todas las fuentes: se pagina con un cursor por fecha (D-09).
- **RN-136 (exportar).** Con el mismo filtro y rango, `text/csv` en UTF-8 con BOM para Excel, hasta 10 000 filas (D-10).

### 6.2 Tipos de movimiento y fuentes

| Tipo | Fuente | Dueño | Disponible |
| --- | --- | --- | --- |
| `CUENTA_ESTADO` (alta, aprobación, rechazo, suspensión, baja, reactivación) | `usuarios_historial_estado` | Perfil 1 | Sí |
| `CUENTA_EDICION` (datos, rol, sede, contraseña restablecida) | `usuarios_historial_cambios` | Perfil 1 | Sí |
| `SANCION` (llamado, anulación, falta, suspensión por USR-09) | `llamados_atencion`, `faltas`, historial con `origen` | Perfil 1 | Cuando se mergee SPEC-13 Fase A |
| `DELEGACION` (inicio, revocación, vencimiento) | `delegaciones_superadmin` | Perfil 1 | Cuando se mergee SPEC-13 Fase B |
| `PARAMETRO` (cambio de valor) | `parametros_globales_historial` | Perfil 1 | Sí |
| `ORDEN` (alta, aprobación, rechazo, cancelación, ajuste) y `ENTREGA` (entrega y devolución de líneas) | `ordenes_historial_estado`, `detalles_prestamo` | Perfil 3 | `CH-04` |
| `RESERVA` (alta y cambios de estado) y `BLOQUEO` (alta y reversión) | `reservas_espacios`, `bloqueos_espacios` | Perfil 4 | Alta y bloqueos con `CH-05`; transiciones de reservas con `CH-06` |

Contrato de cada fuente (spec §8.1):

```python
async def movimientos(
    db: AsyncSession,
    *,
    sedes: list[SedeEnum] | None,   # None = sin filtro (sólo SUPERADMIN)
    desde: datetime,
    hasta: datetime,
    persona_id: int | None = None,  # actor o afectado
    antes_de: datetime | None = None,  # cursor (RN-135)
    limite: int = 50,
) -> list[Movimiento]:
    """Movimientos de este módulo en el rango, del más nuevo al más viejo. Sin commit."""
```

`Movimiento` es un `dataclass` de `app/core/auditoria.py` (`fecha`, `tipo`, `sede`, `actor_id`, `afectado`, `resumen`, `referencia`), para que ningún módulo dependa de `audit`.

### 6.3 Endpoints (`/api/v1/audit`)

| Método y ruta | Qué hace |
| --- | --- |
| `GET /movimientos?desde=&hasta=&sede=&tipo=&persona_id=&antes_de=&limit=` | Movimientos visibles para el actor (RN-130), con `siguiente` (cursor) y `fuentes_pendientes` (RN-134) |
| `GET /movimientos.csv?…` | Lo mismo en CSV (RN-136) |

### 6.4 Frontend (`features/audit`, pantalla "Historial de Solicitudes")

- Se renombra a "Auditoría" ("Movimientos del sistema"), dentro de Administración (D-11).
- Filtros: rango de fechas (por defecto, los últimos 7 días), sede (sólo `SUPERADMIN`), tipos (chips) y persona (buscador sobre el directorio).
- Tabla con fecha, tipo, sede, actor, afectado y resumen; enlace al recurso cuando corresponde; "Cargar más" con el cursor; "Exportar CSV".
- Aviso de fuentes pendientes (RN-134).

---

## 7. Códigos de error nuevos

| HTTP | `code` | Cuándo |
| --- | --- | --- |
| `404` | `NOTA_NO_ENCONTRADA` | La nota no existe o el actor no puede verla (RN-126) |
| `409` | `CONFLICTO_VERSION` | Edición de una nota con versión vieja (RN-124; mismo código que `config`) |
| `422` | `RANGO_INVALIDO` | Rango de auditoría faltante, invertido o mayor que `auditoria.max_dias_consulta` (RN-135) |

Se reutilizan `PERMISO_INSUFICIENTE`, `SEDE_FUERA_DE_ALCANCE` y `VALIDACION`.

---

## 8. Criterios de aceptación

### 8.1 Fase A — `tests/notes/test_notas.py`

| ID | Criterio | Cubre |
| --- | --- | --- |
| AC-169 | Un `ADMIN_LOCAL` crea una nota del equipo: queda con su sede aunque mande otra (o `403 SEDE_FUERA_DE_ALCANCE`, según D-06), y la ve otro administrador de su sede | RN-122, RN-123 |
| AC-170 | Un administrador de la otra sede no la ve en la lista y recibe `404` en el detalle; el `SUPERADMIN` la ve | RN-122, RN-126 |
| AC-171 | Una nota personal no la ve nadie más, ni el `SUPERADMIN`: `404` | RN-122, D-03 |
| AC-172 | Una nota del equipo con "Ambas sedes" (sólo `SUPERADMIN`) la ven los administradores de las dos sedes | RN-122, RN-123 |
| AC-173 | Título o contenido vacíos, más de 10 etiquetas o una etiqueta de más de 30 caracteres: `422`; las etiquetas se guardan normalizadas y sin repetir | RN-121 |
| AC-174 | Sólo el autor edita; otro administrador recibe `404` o `403` según la visibilidad; una edición con versión vieja: `409 CONFLICTO_VERSION` | RN-124 |
| AC-175 | Archivar la saca de la lista por defecto y queda con `archivadas=true`; desarchivar la devuelve; el `SUPERADMIN` archiva una del equipo ajena | RN-125, D-04 |
| AC-176 | Búsqueda por texto en título y contenido, filtro por etiqueta, visibilidad y "mías", con paginación | A3 |
| AC-177 | `GET /etiquetas` cuenta sólo las de notas visibles para el actor | A4, P6 |
| AC-178 | Estudiantes y docentes: `403` en todas las rutas | RN-120 |
| AC-179 | Migración `0027`: upgrade → downgrade → upgrade y esquema igual a los modelos (`tests/test_migraciones.py`) | §4.2 |

### 8.2 Fase B — verificación manual (`tasks.md`)

| ID | Criterio | Cubre |
| --- | --- | --- |
| AC-180 | Cada fila de §5.1 queda verificada en `develop` con un estudiante y un docente, con archivo y línea, o con su pedido `CH-` abierto | USR-06, USR-07 |

### 8.3 Fase C — `tests/audit/test_movimientos.py`

| ID | Criterio | Cubre |
| --- | --- | --- |
| AC-181 | Aprobar, suspender y editar una cuenta, y cambiar un parámetro, aparecen como movimientos con actor, afectado y resumen, del más nuevo al más viejo | RN-131, §6.2 |
| AC-182 | Un `ADMIN_LOCAL` ve sólo los de su sede; no ve parámetros, delegaciones ni cuentas de Superadministradores | RN-130 |
| AC-183 | Filtros por tipo, persona y rango; un rango de más de 90 días o invertido: `422 RANGO_INVALIDO` | RN-135 |
| AC-184 | El cursor devuelve la página siguiente sin repetir ni saltear movimientos con la misma fecha | RN-135, D-09 |
| AC-185 | Una edición de email o teléfono muestra el campo, no el valor | RN-133, P6 |
| AC-186 | Sin la función de `loans` o de `spaces`, responde con las demás fuentes y las lista en `fuentes_pendientes` | RN-134 |
| AC-187 | El CSV respeta el filtro, la jurisdicción y el tope de filas | RN-136 |
| AC-188 | Con SPEC-13 mergeado: llamados, faltas, suspensiones y delegaciones aparecen con su tipo | §6.2 |

### 8.4 Frontend (`npm run typecheck`, `npm run build`, Vitest y recorrido manual)

| ID | Criterio |
| --- | --- |
| AC-189 | Notas: crear, editar, archivar, filtrar por etiqueta y buscar; una nota personal no aparece en la sesión de otro administrador |
| AC-190 | Auditoría: un `ADMIN_LOCAL` y un `SUPERADMIN` filtran por tipo y fecha, cargan más y exportan el CSV |

---

## 9. Casos de borde

| ID | Caso | Resultado |
| --- | --- | --- |
| EC-75 | Un `ADMIN_LOCAL` recibe una delegación (SPEC-13) | Mientras dura, ve las notas del equipo de ambas sedes; sus notas siguen siendo suyas. Al terminar, vuelve a ver sólo las de su sede |
| EC-76 | Un administrador pasa a `DOCENTE` | Ya no entra a Anotaciones; sus notas del equipo siguen visibles para el resto (RN-127) |
| EC-77 | Dos pestañas del autor editan la misma nota | La segunda recibe `409 CONFLICTO_VERSION` (RN-124) |
| EC-78 | Un movimiento se refiere a una cuenta o una orden de otra sede (por ejemplo, el `SUPERADMIN` mueve a alguien de sede) | Se muestra a los administradores de la sede del afectado en el momento del movimiento; si la fuente no guarda esa sede, la actual (Q-04) |
| EC-79 | Muchos movimientos con la misma fecha y hora | El cursor usa `(fecha, tipo, id)` para no repetir ni saltear (AC-184) |
| EC-80 | Una fuente falla con un error inesperado | Responde `500` como cualquier error; no se oculta (sólo "función inexistente" es RN-134) |

---

## 10. Requisitos no funcionales

| ID | Requisito |
| --- | --- |
| NFR-33 | La lista de notas y la auditoría responden en menos de 1 s con 10 000 notas y 100 000 movimientos en el rango por defecto (índices de §4.2 y filtros en cada fuente) |
| NFR-34 | Cobertura ≥ 90 % de las líneas nuevas de `notes` y `audit` (P7) |
| NFR-35 | Las invariantes de las notas viven en PostgreSQL: `CHECK` de contenido, etiquetas, sede y archivo (P5) |
| NFR-36 | Ningún resumen de auditoría ni nota del equipo expone datos personales del afectado más allá de nombre y apellido (P6) |

---

## 11. Preguntas y decisiones

### 11.1 Preguntas para la referente

| ID | Pregunta | Valor por defecto mientras tanto |
| --- | --- | --- |
| Q-01 | USR-06: ¿"cancelar solicitudes en curso" incluye una orden aprobada que todavía no se retiró? | Sólo pendientes, como hoy (CU-L03) |
| Q-02 | USR-07: ¿"equipos utilizados" es la lista de órdenes o hace falta ver cada equipo que la persona retiró? | La lista de órdenes; `CH-02` queda como mejora |
| Q-03 | GLO-05: si un administrador se va, ¿sus notas personales deberían pasar a alguien? | No: quedan inaccesibles (RN-127) |

### 11.2 Preguntas para el equipo

| ID | Pregunta | Propuesta |
| --- | --- | --- |
| Q-04 | Auditoría: ¿la sede de un movimiento es la del momento o la actual del afectado? | La del momento si la fuente la guarda; si no, la actual (EC-78) |
| Q-05 | ¿Hace falta purgar movimientos viejos? | No por ahora: cada módulo conserva su historial |
| Q-06 | "Tags institucionales" (ERS GLO-05): ¿una lista cerrada que define el `SUPERADMIN` o etiquetas libres? | Libres con autocompletado (D-02) |

### 11.3 Decisiones

> **Resueltas el 2026-12-15:** el Perfil 1 adoptó todas las recomendaciones (columna "Recomendación"; ADR-032).

| ID | Pregunta | Opciones | Recomendación |
| --- | --- | --- | --- |
| D-01 | ¿Un spec para los cuatro requisitos? | (a) Uno con tres fases · (b) Uno por requisito | **(a)**: son lo que le queda al Perfil 1 y comparten la revisión; cada fase con código va en su PR |
| D-02 | ¿Cómo se comparte una nota ("tags institucionales")? | (a) Visibilidad `PERSONAL`/`EQUIPO` y etiquetas libres · (b) Lista cerrada de etiquetas institucionales que, al asignarse, hacen la nota visible · (c) Las dos | **(a)**: separa quién la ve de cómo se clasifica, y no obliga a mantener una lista. Si la referente pide una lista cerrada (Q-06), se suma como parámetro sin cambiar el modelo |
| D-03 | ¿El `SUPERADMIN` puede leer notas personales ajenas? | (a) No · (b) Sí | **(a)**: "personal" tiene que significar personal (P6); la auditoría (USR-08) es de movimientos, no de notas |
| D-04 | ¿Quién archiva una nota del equipo? | (a) El autor y el `SUPERADMIN` · (b) Sólo el autor · (c) Cualquier administrador con jurisdicción | **(a)**: permite moderar una nota inadecuada sin dar poder de borrado a todos |
| D-05 | ¿Bloqueo optimista en las notas? | (a) `version` · (b) No, gana la última | **(a)**: es el mismo patrón que `config`; evita perder texto con dos pestañas |
| D-06 | `ADMIN_LOCAL` que manda otra sede en una nota del equipo | (a) `403 SEDE_FUERA_DE_ALCANCE` · (b) Se ignora y se usa la suya | **(a)**: es lo que hace `sede_para_alta` en el resto del sistema |
| D-07 | ¿De dónde sale la auditoría? | (a) Cada módulo expone `movimientos(...)` y `audit` los une · (b) Tabla central de eventos a la que escriben todos · (c) `audit` lee las tablas de los otros módulos | **(a)**: no cambia cómo escriben los módulos, respeta P3 y usa el historial que ya existe. (b) obliga a tocar todos los módulos y a migrar el pasado; (c) acopla `audit` al esquema ajeno |
| D-08 | ¿Dónde vive el contrato `Movimiento`? | (a) `app/core/auditoria.py` · (b) `audit` | **(a)**: las fuentes no deben importar el módulo que las consume |
| D-09 | Paginación de la auditoría | (a) Cursor por fecha · (b) `limit`/`offset` con total | **(a)**: el total y el `offset` sobre varias fuentes obligan a traer todo |
| D-10 | ¿Exportar a CSV? | (a) Sí, con tope · (b) No | **(a)**: el ERS habla de "auditar los movimientos"; exportar es lo que hace un auditor. Es barato |
| D-11 | ¿Qué pantalla? | (a) La existente `admin-dashboard`, renombrada "Auditoría" · (b) Una nueva | **(a)**: el menú ya la tiene, vacía |
| D-12 | ¿Orden de las fases? | (a) A, C (con las fuentes del Perfil 1), B en paralelo · (b) B primero | **(a)**: la A no depende de nadie; la B es verificación y pedidos, sin código |

---

## 12. Coordinación

| ID | Para | Pedido | Bloquea |
| --- | --- | --- | --- |
| CH-01 | Perfil 3 (`loans`) | Si Q-01 confirma que "en curso" incluye una orden aprobada sin retirar, permitir que el solicitante la cancele (y liberar las unidades), con su test | USR-06 completo |
| CH-02 | Perfil 3 (`loans`) | Una vista o filtro en "Mis solicitudes" de los equipos que la persona retiró y devolvió (líneas), si Q-02 lo pide | USR-07 completo (mejora) |
| CH-03 | Perfil 4 (`spaces`) | Confirmar que "Mis reservas" muestra las reservas pasadas; si no, sumarlas | USR-07 completo |
| CH-04 | Perfil 3 (`loans`) | Función pública `movimientos(db, *, sedes, desde, hasta, persona_id, antes_de, limite)` con el contrato de §6.2, que lea `ordenes_historial_estado` y las entregas y devoluciones de `detalles_prestamo` | Tipos `ORDEN` y `ENTREGA` de la auditoría |
| CH-05 | Perfil 4 (`spaces`) | Función pública `movimientos(...)` con el alta de reservas y el alta y la reversión de bloqueos | Tipos `RESERVA` y `BLOQUEO` |
| CH-06 | Perfil 4 (`spaces`) | Guardar las transiciones de las reservas con actor (tabla de historial, como `ordenes_historial_estado`), para que la auditoría muestre quién aprobó, rechazó o canceló | Transiciones de `RESERVA` |
| CH-07 | Todos | Informativo: la pantalla "Historial de Solicitudes" pasa a llamarse "Auditoría" | — |

---

## 13. Trazabilidad

| Requisito | Reglas | Endpoints o funciones | Tests |
| --- | --- | --- | --- |
| GLO-05 | RN-120…RN-128 | `/api/v1/notes/notas`, `/api/v1/notes/etiquetas` | AC-169…AC-179, AC-189 |
| USR-06 | RN-129 | `GET /loans/ordenes/mias`, `GET /spaces/reservas`, cancelaciones de SPEC-05 y SPEC-08 | AC-180 (`tasks.md`, B-01). `tests/loans/test_consulta.py` (lista propia, filtro por estado, orden), `tests/loans/test_rechazar_cancelar.py` (`test_el_dueño_cancela_su_orden_pendiente` y siguientes), `tests/spaces/test_espacios_reservas.py` (`test_privacidad_de_reservas`, `test_dueno_cancela`, `test_dueno_no_cancela_pasada`), `misSolicitudesVista.test.ts`. `CH-01` si Q-01 lo pide |
| USR-07 | RN-129 | Mismas listas | AC-180 (`tasks.md`, B-01). Mismos tests; las reservas pasadas, por el recorrido (`CH-03` cerrado). `CH-02` si Q-02 lo pide |
| USR-08 | RN-130…RN-136 | `GET /api/v1/audit/movimientos`, `…/movimientos.csv`, funciones `movimientos` de cada módulo | AC-181…AC-188, AC-190 |

---

## 14. Historial de cambios

| Versión | Fecha | Autor | Cambio |
| --- | --- | --- | --- |
| 1.0.1 | 2026-12-24 | Perfil 1 (con asistencia de IA) | Editorial: trazabilidad de USR-06 y USR-07 en §13 con el resultado de la Fase B. No cambia reglas ni contratos |
| 1.0.0 | 2026-12-15 | Perfil 1 | **Aprobado** con las recomendaciones de §11.3 (D-01…D-12; ADR-032). Q-01…Q-06 siguen abiertas con sus valores por defecto. Plan y tareas aprobados el mismo día |
| 0.1.0 | 2026-12-15 | Perfil 1 (con asistencia de IA) | Borrador inicial a partir de GLO-05, USR-06, USR-07 y USR-08 del ERS (y sus casos de uso), ADR-018, §5 de `docs/perfiles.md` y el estado de `develop` al 15/12. Decisiones D-01…D-12 con recomendación; preguntas Q-01…Q-06 |
