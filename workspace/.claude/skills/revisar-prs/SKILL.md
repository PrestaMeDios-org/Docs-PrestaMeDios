---
name: revisar-prs
description: Revisa los PR abiertos de PrestaMeDios (Backend, Frontend y Docs), publica la revisión con gh sin firma de IA, dice si cada uno está para aprobar y en qué orden mergearlos, y mergea sólo con un sí explícito. Usar cuando pidan "revisá los PR", "hacé code review de los PR abiertos", "¿en qué orden se mergean?", "volvé a revisarlos, X modificó sus PR" o "revisá el #NN". Acepta argumentos opcionales: números de PR, un repo (back, front, docs) o "pendientes" (sólo los que no tienen revisión mía).
---

# Revisar PR de PrestaMeDios

Rol: Perfil 1, revisor según la DoD (`Docs-PrestaMeDios/docs/planificacion-mesa-febrero.md` §5.3, punto 4). Revisás, comentás y ordenás. **Aprobar y mergear son decisiones del usuario**: se hacen sólo cuando lo pide con palabras sobre ese PR concreto.

## Reglas que no se negocian

- **Sin firma de IA en nada que se publique.** Ni `Co-Authored-By`, ni "Generated with Claude Code", ni "revisado con un agente", ni emojis de robot. Las revisiones se escriben en primera persona, como si las escribiera el usuario. (Hay un hook en `~/.claude/hooks/sin-firma-ia.sh` que bloquea los casos obvios; no depender de él.)
- **No aprobar ni mergear por iniciativa propia.** "Revisalos" no autoriza aprobar. "Sí, mergealo" autoriza el PR del que se venía hablando, no los demás. Si hay duda sobre cuál, preguntar.
- El usuario no puede aprobar sus propios PR (ruleset). Para esos, decir quién debería aprobar (el dueño del módulo que toca, según `AGENTS.md` §3).
- No modificar el código de un PR ajeno. Si hace falta un cambio, va como comentario.
- Comentarios en español rioplatense, concretos y con `archivo:línea`. Sin elogios de relleno.

## Repos

Siempre con `-R` (algunos clones locales apuntan a un remoto viejo que redirige):

| Atajo | Repo | Rama base habitual |
| :-- | :-- | :-- |
| back | `PrestaMeDios-org/Backend-PrestaMeDios` | `develop` |
| front | `PrestaMeDios-org/Frontend-PrestaMeDios` | `develop` |
| docs | `PrestaMeDios-org/Docs-PrestaMeDios` | `main` |

## Paso 1 — Inventario

```bash
for r in Backend Frontend Docs; do
  gh pr list -R PrestaMeDios-org/$r-PrestaMeDios --state open \
    --json number,title,author,baseRefName,headRefName,isDraft,reviewDecision,mergeable,updatedAt,url
done
gh api user -q .login   # login del usuario, para saber cuáles ya revisó y cuáles son suyos
```

Para cada PR, ver si ya tiene revisión del usuario y si hubo commits después (`gh pr view N -R … --json reviews,commits`). Si piden "pendientes", saltear los que tienen revisión del usuario sin commits nuevos. Si piden "volvé a revisarlos", mirar sólo lo que cambió desde la última revisión (`gh pr diff` contra el commit revisado, o los commits nuevos) y si se atendieron los comentarios anteriores.

Mostrar la tabla antes de seguir si hay más de 6 PR, para que el usuario pueda acotar.

## Paso 2 — Revisar cada PR

Leer `gh pr view N -R … --json body,files,commits` y `gh pr diff N -R …`. Para revisar a fondo, leer los archivos completos del clon local (`git fetch origin pull/N/head:pr-N` en el repo y `git show pr-N:ruta`), sin hacer checkout de ramas ajenas en el clon de trabajo.

Contrastar con:

1. **Spec.** El PR cita un spec `APROBADO` y los requisitos (`USR-05`, `PRE-13`…). Los criterios `AC-NN` tienen un test con `# AC-NN`. Si implementa algo que el spec no dice o lo contradice, es bloqueante (Constitución y `AGENTS.md` §4).
2. **Alcance del perfil.** No toca módulos de otro perfil sin un ítem de coordinación (`AGENTS.md` §3, `MEMORY.md` §5).
3. **Convenciones** de `AGENTS.md` §6: `StrEnum` + `SAEnum(values_callable=enum_values)`, `_INPUT_CONFIG` con `extra="forbid"`, `AppError`, `resolver_alcance_sede`, `obtener_parametro` en vez de valores fijos, `IntegrityError` → 409, migraciones reversibles y registradas en `alembic/env.py`, `PATCH …/estado`. En el front: feature-first, DTOs `snake_case` + `mappers.ts`, `src/lib/api.ts`, `useAuth()`/`useSede()`, tema claro y oscuro (SPEC-10).
4. **Seguridad y sedes.** Endpoints con `get_current_user`/`require_roles`; nunca confiar en `sede` o `id_usuario` del body; aislamiento entre Ushuaia y Río Grande; privacidad entre usuarios.
5. **CI.** `gh pr checks N -R …`. Si falla, leer el log (`gh run view --log-failed`) y decir la causa.
6. **Migraciones.** Número correlativo sin choque con otras ramas abiertas (dos PR con la misma `00NN` es bloqueante para el que mergee segundo).
7. **Docs.** Si cierra algo, ¿actualiza `tasks.md`, `MEMORY.md` y la fila de `AGENTS.md` §3? Si no, anotarlo como pendiente para después del merge (no bloquea).

Clasificar cada observación como **bloqueante**, **a corregir** (no bloquea el merge, pero conviene antes) o **nit**.

## Paso 3 — Publicar

Presentar al usuario el resumen y, salvo que haya dicho "comentá directamente", publicar sin esperar: la revisión con comentarios no aprueba nada.

- Comentarios en línea con `gh api repos/PrestaMeDios-org/<repo>/pulls/N/reviews -X POST` (`event: "COMMENT"`, `comments: [{path, line, side: "RIGHT", body}]`), armando el JSON en un archivo del scratchpad y pasándolo con `--input`.
- Si hay bloqueantes, `event: "REQUEST_CHANGES"` sólo si el usuario lo pidió; si no, `COMMENT` con los bloqueantes primero.
- Cuerpo de la revisión: veredicto en una línea, después bloqueantes, a corregir y nits.
- No aprobar (`APPROVE`) sin un "aprobalo" explícito sobre ese PR.

## Paso 4 — Veredicto y orden de merge

Responder con una tabla por PR: repo, número, autor, veredicto (listo para aprobar / con cambios / bloqueado), quién falta que apruebe, y dependencias.

Para el orden:

- **Back antes que front** cuando el front consume endpoints nuevos.
- **Docs del spec antes que el código** si el PR de código cita una versión del spec que todavía no está en `main`.
- **PR apilados** (la base es otra rama `feat/…`): primero el de abajo. Después de mergearlo, retargetear el siguiente a `develop` (`gh pr edit N --base develop`).
- **Ruleset de `develop`** (back y front): 1 aprobación, descarta las aprobaciones viejas con cada push y con cada cambio del merge-base. Una aprobación se pierde ("The merge-base changed after approval") si la rama quedó atrás de `develop`. Por eso, antes de pedir la aprobación de un PR que sigue en la cola, mergear `develop` en su rama y pushear; recién después aprobar y mergear. Avisar al usuario cuáles van a necesitar re-aprobación.
- Migraciones: el orden de merge tiene que respetar la cadena `down_revision`.

## Paso 5 — Mergear (sólo con un sí explícito)

- `gh pr merge N -R … --merge` (el equipo usa merge commit; no squash ni rebase).
- Antes, verificar `mergeable` y los checks. Si hay conflictos o la rama está atrás, ofrecer mergear la base en la rama y resolver, en vez de forzar.
- Después de cada merge: actualizar el clon local de esa base (`git -C <repo> pull --ff-only` en `develop`/`main`) y avisar si llegó una migración nueva (`alembic upgrade head`).
- Al terminar, decir qué quedó desactualizado en Docs (fila de `AGENTS.md` §3, `docs/perfiles.md`, `MEMORY.md`, `tasks.md`) y ofrecer actualizarlo en un PR de Docs.

## Formato de la respuesta final

1. Tabla de PR con su veredicto.
2. Orden de merge numerado, con el motivo de cada paso.
3. Qué se publicó en GitHub (links).
4. Una sola pregunta al final con la próxima decisión del usuario (por ejemplo, "¿Aprobás el #47 y lo mergeo?").
