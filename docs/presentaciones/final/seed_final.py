"""Datos de la demo de la presentación final (guion-demo.md).

Primero corre el script de la demo del 12/11 (../demo-2026-11-12/seed_demo.py), que
carga cuentas, catálogo, espacios y solicitudes, y después suma lo que pide el guion
final: horario y correo de cada sede, un préstamo entregado, uno demorado, uno devuelto
con observación, solicitudes rechazada y cancelada, un pedido de alta gama con aval y
dos reservas que compiten por la misma franja.

Todo pasa por la API real, igual que en el script base. La API no deja pedir equipos
para el pasado, así que los tres préstamos con historia se crean con fechas válidas y
después se les corrigen las fechas en la base.

Es idempotente: si los datos de esta parte ya están, no los repite. Las fechas dependen
del día: para la presentación, correrlo esa misma mañana sobre una base recién creada.

Uso, desde la carpeta Backend-PrestaMeDios con el .venv activo, igual que el script base:
    python <ruta>/seed_final.py <contraseña-de-la-demo>
Sólo para bases de prueba: crea cuentas con una contraseña conocida.
"""

import asyncio
import runpy
from datetime import date, datetime, time, timedelta
from pathlib import Path

# El script base valida la contraseña y el entorno, y carga sus datos.
BASE = runpy.run_path(
    str(Path(__file__).resolve().parents[1] / "demo-2026-11-12" / "seed_demo.py"), run_name="__main__"
)

import httpx  # noqa: E402
from sqlalchemy import select, update  # noqa: E402

from app.core.enums import RolUsuario  # noqa: E402
from app.core.security import crear_access_token  # noqa: E402
from app.database import AsyncSessionLocal, engine  # noqa: E402
from app.main import app  # noqa: E402
from app.modules.loans.models import DetallePrestamo, OrdenHistorialEstado, OrdenPedido  # noqa: E402
from app.modules.users.models import Usuario  # noqa: E402

API, PASSWORD, ZONA_LAB = BASE["API"], BASE["PASSWORD"], BASE["ZONA_LAB"]
DIA_1, DIA_2 = BASE["DIA_1"], BASE["DIA_2"]
ok, habil, a_las = BASE["ok"], BASE["habil"], BASE["a_las"]

USUARIOS = [
    # email, nombre, apellido, dni, rol, sede, telefono
    ("admin.rg.demo@example.com", "Bruno", "Prueba", "90000006", "ADMIN_LOCAL", "Río Grande", "+54 2964 400006"),
    ("valentina.demo@example.com", "Valentina", "Prueba", "90000007", "ESTUDIANTE", "Ushuaia", "+54 2901 400007"),
    ("tomas.demo@example.com", "Tomás", "Prueba", "90000008", "ESTUDIANTE", "Ushuaia", "+54 2901 400008"),
]

# Horarios confirmados por la referente en diciembre de 2026; los correos son ficticios.
PARAMETROS = {
    "horario.ushuaia.apertura": "09:00",
    "horario.ushuaia.cierre": "16:00",
    "horario.rio_grande.apertura": "10:00",
    "horario.rio_grande.cierre": "17:00",
    "contacto.ushuaia.email": "laboratorio.ushuaia@example.com",
    "contacto.rio_grande.email": "laboratorio.riogrande@example.com",
}

# PDF mínimo de una página en blanco: `files` controla el tipo por los bytes.
AVAL_PDF = (
    b"%PDF-1.4\n1 0 obj<</Type/Catalog/Pages 2 0 R>>endobj\n"
    b"2 0 obj<</Type/Pages/Kids[3 0 R]/Count 1>>endobj\n"
    b"3 0 obj<</Type/Page/Parent 2 0 R/MediaBox[0 0 595 842]>>endobj\n"
    b"trailer<</Root 1 0 R>>\n%%EOF\n"
)


def habil_atras(dias: int) -> date:
    """El día hábil que cae ``dias`` atrás o, si es fin de semana, el anterior."""
    d = date.today() - timedelta(days=dias)
    while d.weekday() >= 5:
        d -= timedelta(days=1)
    return d


def instante(dia: date, hora: int) -> datetime:
    return datetime.combine(dia, time(hora), ZONA_LAB)


async def mover_fechas(
    orden_id: int, *, retiro: datetime, devolucion: datetime, devuelto: datetime | None = None
) -> None:
    """Lleva una orden ya entregada (o devuelta) a sus fechas del guion."""
    pedido, resuelto = retiro - timedelta(days=2), retiro - timedelta(days=1)
    linea = {
        "retiro_pactado": retiro, "devolucion_pactada": devolucion, "fin_ocupacion": devolucion,
        "entregado_en": retiro,
    }
    if devuelto is not None:
        linea["devuelto_en"] = devuelto
    async with AsyncSessionLocal() as db:
        await db.execute(update(DetallePrestamo).where(DetallePrestamo.orden_id == orden_id).values(**linea))
        await db.execute(
            update(OrdenPedido).where(OrdenPedido.id == orden_id)
            .values(fecha_solicitud=pedido, resuelto_en=resuelto)
        )
        await db.execute(
            update(OrdenHistorialEstado).where(OrdenHistorialEstado.orden_id == orden_id)
            .values(created_at=resuelto)
        )
        await db.commit()


async def main() -> None:
    # El script base usó el motor en otro bucle de asyncio: se descartan esas conexiones.
    engine.sync_engine.dispose(close=False)

    async with AsyncSessionLocal() as db:
        sa = (
            await db.execute(select(Usuario).where(Usuario.rol == RolUsuario.SUPERADMIN).order_by(Usuario.id))
        ).scalars().first()
        token, _ = crear_access_token(usuario_id=sa.id, rol=sa.rol, sede=sa.sede, token_version=sa.token_version)
    H = {"Authorization": f"Bearer {token}"}

    async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url="http://demo") as c:
        print("\nPresentación final · usuarios")
        for email, nombre, apellido, dni, rol, sede, tel in USUARIOS:
            ok(await c.post(f"{API}/users", headers=H, json={
                "email": email, "password": PASSWORD, "nombre": nombre, "apellido": apellido,
                "dni": dni, "telefono": tel, "rol": rol, "sede": sede,
            }), f"{rol} {sede}: {email}")
        async with AsyncSessionLocal() as db:
            await db.execute(
                update(Usuario).where(Usuario.email.in_([x[0] for x in USUARIOS])).values(debe_cambiar_password=False)
            )
            await db.commit()

        print("Horario y correo de cada sede")
        for clave, valor in PARAMETROS.items():
            actual = (await c.get(f"{API}/config/parametros/{clave}", headers=H)).json()
            if actual["valor"] == valor:
                print(f"  · {clave} (ya tenía {valor})")
                continue
            ok(await c.put(f"{API}/config/parametros/{clave}", headers=H, json={
                "valor": valor, "version": actual["version"], "motivo": "Datos de la demo",
            }), f"{clave} = {valor}")

        async def sesion(email: str) -> dict:
            r = await c.post(f"{API}/auth/login", json={"email": email, "password": PASSWORD})
            if r.status_code != 200:
                raise SystemExit(f"  ✗ login {email}: {r.status_code} {r.text}")
            return {"Authorization": f"Bearer {r.json()['access_token']}"}

        carla = await sesion("admin.ushuaia.demo@example.com")
        lucia = await sesion("estudiante.demo@example.com")
        valentina = await sesion("valentina.demo@example.com")
        tomas = await sesion("tomas.demo@example.com")

        print("Reservas que compiten por la misma franja")
        espacios = (await c.get(f"{API}/spaces/espacios", headers=H, params={"sede": "Ushuaia"})).json()
        aula = next(e["id_espacio"] for e in espacios if e["nombre"] == "Aula-Estudio")
        for quien, H_, motivo in (("Lucía", lucia, "Entrevista para el corto (prueba)"),
                                  ("Valentina", valentina, "Ensayo de podcast (prueba)")):
            ok(await c.post(f"{API}/spaces/reservas", headers=H_, json={
                "id_espacio": aula, "fecha_reserva": DIA_2.isoformat(),
                "hora_inicio": "13:00:00", "hora_fin": "15:00:00", "motivo": motivo,
            }), f"pendiente: {quien}, Aula-Estudio {DIA_2.isoformat()} 13–15")

        print("Préstamos con historia")
        if (await c.get(f"{API}/loans/ordenes/mias", headers=tomas)).json():
            print("  · se saltea (Tomás ya tiene órdenes)")
            return
        catalogo = (await c.get(f"{API}/inventory/equipamiento", headers=H, params={"sede": "Ushuaia"})).json()
        eq = {e["codigo"]: e["id"] for e in catalogo}

        async def pedir(H_: dict, codigo: str, que: str, **extra) -> dict:
            return ok(await c.post(f"{API}/loans/ordenes", headers=H_, json={
                "retiro": a_las(DIA_1, 10), "devolucion": a_las(DIA_2, 15), "acepta_normativa": True,
                "asignatura_id": 101, "items": [{"equipamiento_id": eq[codigo]}], **extra,
            }), que)

        async def resolver(H_: dict, orden: dict, que: str, **cambio) -> None:
            ok(await c.patch(f"{API}/loans/ordenes/{orden['id']}/estado", headers=H_, json=cambio), que)

        async def linea(orden: dict, que: str, **cambio) -> None:
            detalle = orden["detalles"][0]["id"]
            ok(await c.patch(f"{API}/loans/ordenes/{orden['id']}/detalles/{detalle}/estado",
                             headers=carla, json=cambio), que)

        async def aprobar_y_entregar(orden: dict) -> None:
            libres = (await c.get(f"{API}/loans/ordenes/{orden['id']}/unidades-libres", headers=carla)).json()
            await resolver(carla, orden, "  aprobada por Carla", estado="aprobada", asignaciones=[
                {"detalle_id": x["detalle_id"], "unidad_fisica_id": x["unidades"][0]} for x in libres
            ])
            await linea(orden, "  entregada en el mostrador", estado="entregado")

        # Devuelto con observación: se ve en el historial de esa unidad (PRE-12, PRE-13).
        o = await pedir(valentina, "CAM-002", "Valentina, Canon")
        await aprobar_y_entregar(o)
        await linea(o, "  devuelta con observación", estado="devuelto", observacion="Vuelve con polvo en el lente.")
        await mover_fechas(o["id"], retiro=instante(habil_atras(14), 10), devolucion=instante(habil_atras(12), 15),
                           devuelto=instante(habil_atras(12), 14))

        # En curso: la notebook está en uso y vuelve en unos días.
        o = await pedir(tomas, "NB-001", "Tomás, notebook")
        await aprobar_y_entregar(o)
        await mover_fechas(o["id"], retiro=instante(habil_atras(3), 11),
                           devolucion=instante(habil(date.today() + timedelta(days=5)), 15))

        # Demorado: tenía que volver hace días y sale en rojo en Gestión de Entregas.
        o = await pedir(tomas, "ILU-001", "Tomás, panel LED")
        await aprobar_y_entregar(o)
        await mover_fechas(o["id"], retiro=instante(habil_atras(7), 10), devolucion=instante(habil_atras(4), 15))

        print("Solicitudes resueltas y de alta gama")
        o = await pedir(valentina, "TRI-001", "Valentina, trípode")
        await resolver(carla, o, "  rechazada por Carla", estado="rechazada",
                       motivo="La asignatura ya tiene un trípode asignado para esa semana.")
        o = await pedir(valentina, "AUD-001", "Valentina, Zoom H5")
        await resolver(valentina, o, "  cancelada por Valentina", estado="cancelada")

        aval = ok(await c.post(f"{API}/files/archivos", headers=valentina, data={"proposito": "AVAL_PRESTAMO"},
                               files={"archivo": ("resolucion-consejo.pdf", AVAL_PDF, "application/pdf")}),
                  "aval en PDF (página en blanco)")
        await pedir(valentina, "CAM-001", "pendiente: Valentina, Sony A7 III (alta gama, con aval)",
                    pdf_aval_id=aval["id"])


asyncio.run(main())
