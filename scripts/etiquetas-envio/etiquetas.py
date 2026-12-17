#!/usr/bin/env python3
"""Etiquetas de envío para impresora térmica: un PDF con una etiqueta por página.

Uso:
    python3 etiquetas.py pedidos.json [--remitente remitente.json] [--desde 1]
                         [--ancho 100 --alto 150] [--sin-remitente] [--salida carpeta]

pedidos.json es una lista de pedidos (ver ejemplo.json):
    [{"nombre": "...", "rut": "...", "fono": "...", "comuna": "...",
      "direccion": "...", "correo": "...", "modelos": ["Talla 39 · Producto"]}]
    "pedido" es opcional: el número de pedido de tu tienda. Si viene, reemplaza al N° de
    etiqueta y el PDF se nombra por los pedidos.
    "envio" es opcional: si no viene, el recuadro queda en blanco para escribirlo a mano.

remitente.json trae tus datos: {"nombre": "...", "rut": "...", "contacto": "..."}.
Con --sin-remitente sale solo el destinatario.

Necesita Python 3.9+ y Google Chrome o Chromium (lo usa para imprimir el PDF).
Hecho por Estudio Svart · estudiosvart.com
"""

import argparse
import html
import json
import shutil
import subprocess
import sys
from datetime import date
from pathlib import Path

SALIDA = Path.cwd() / "etiquetas"
REMITENTE = ("TU TIENDA SPA", "11.111.111-1", "+56 9 1234 5678 · HOLA@TUTIENDA.CL")
ANCHO_MM, ALTO_MM = 100, 150  # rollo térmico 4x6" (100 x 150 mm)
CHROMES = [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
]


def buscar_chrome() -> str:
    for nombre in ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "chrome"):
        ruta = shutil.which(nombre)
        if ruta:
            return ruta
    for ruta in CHROMES:
        if Path(ruta).exists():
            return ruta
    sys.exit("No encontré Google Chrome ni Chromium. Instálalo o abre el .html y guárdalo como PDF.")

# Todas las medidas salen de --u (1 % del ancho), así la etiqueta escala con el rollo.
CSS = """
@page { size: ANCHOmm ALTOmm; margin: 0; }
* { box-sizing: border-box; margin: 0; padding: 0; }
:root { --u: calc(ANCHOmm / 100); --grueso: calc(var(--u) * 0.7); --fino: calc(var(--u) * 0.25);
        --aire: calc(var(--u) * 3.5); }
body { font-family: Arial, Helvetica, sans-serif; color: #000; }
.etiqueta { width: ANCHOmm; height: ALTOmm; padding: calc(var(--u) * 3.5); display: flex;
            overflow: hidden; page-break-after: always; }
.etiqueta:last-child { page-break-after: auto; }
.marco { border: var(--grueso) solid #000; flex: 1; min-height: 0; display: flex;
         flex-direction: column; }

.rotulo { display: block; font-size: calc(var(--u) * 2.2); font-weight: 700;
          letter-spacing: 0.14em; margin-bottom: calc(var(--u) * 0.4); }

/* cuadrado de arriba: remitente, destinatario y envío; los modelos usan lo que sobra */
.datos { aspect-ratio: 1; flex-shrink: 0; display: flex; flex-direction: column;
         overflow: hidden; }

.cabecera { display: grid; grid-template-columns: calc(var(--u) * 22) 1fr;
            border-bottom: var(--grueso) solid #000; flex-shrink: 0; }
.numero { background: #000; color: #fff; display: flex; flex-direction: column;
          align-items: center; justify-content: center; padding: calc(var(--u) * 1.4) 0;
          -webkit-print-color-adjust: exact; print-color-adjust: exact; }
.numero b { font-size: calc(var(--u) * 10); line-height: 1; }
.numero.web b { font-size: calc(var(--u) * 6.5); }
.remitente { padding: calc(var(--u) * 1.4) var(--aire); display: flex; flex-direction: column;
             justify-content: center; }
.remitente b { font-size: calc(var(--u) * 4.2); line-height: 1.1; }
.remitente p { font-size: calc(var(--u) * 2.4); line-height: 1.3; }

.campo { padding: calc(var(--u) * 1.3) var(--aire); border-bottom: var(--fino) solid #000;
         flex-shrink: 0; }
.campo b { display: block; font-size: calc(var(--u) * 4.2); line-height: 1.12;
           min-height: 1.12em; overflow-wrap: anywhere; }
.campo.nombre b { font-size: calc(var(--u) * 5.2); }
.campo.correo b { font-size: calc(var(--u) * 3.4); }
.par { display: grid; grid-template-columns: 1fr 1fr; border-bottom: var(--fino) solid #000;
       flex-shrink: 0; }
.par .campo { border-bottom: none; }
.par .campo + .campo { border-left: var(--fino) solid #000; }

/* el envío se escribe a mano: se queda con el espacio libre del cuadrado */
.envio { border-top: var(--grueso) solid #000; margin-top: calc(var(--fino) * -1);
         padding: calc(var(--u) * 1.4) var(--aire); flex: 1 1 0; min-height: calc(var(--u) * 10); }
.envio b { font-size: calc(var(--u) * 5); }

.modelo { flex: 1 1 0; min-height: 0; overflow: hidden; border-top: var(--grueso) solid #000;
          padding: calc(var(--u) * 1.6) var(--aire); }
.modelo p { font-size: calc(var(--u) * 4.6); font-weight: 700; line-height: 1.2;
            padding: calc(var(--u) * 0.9) 0; border-bottom: var(--fino) dashed #000; }
.modelo p:last-child { border-bottom: none; }
/* pedido cargado (3+ modelos o dirección larga): se achica para que nada se corte */
.denso .campo b { font-size: calc(var(--u) * 3.7); }
.denso .campo.nombre b { font-size: calc(var(--u) * 4.6); }
.denso .campo.correo b { font-size: calc(var(--u) * 3.1); }
.denso .modelo p { font-size: calc(var(--u) * 4); padding: calc(var(--u) * 0.8) 0; }
"""


def texto(valor: object) -> str:
    return html.escape(str(valor or "").strip().upper())


def campo(rotulo: str, valor: object, clase: str = "") -> str:
    # el correo se imprime en minúsculas, tal como se escribe
    dato = html.escape(str(valor or "").strip().lower()) if clase == "correo" else texto(valor)
    return (
        f'<div class="campo {clase}"><span class="rotulo">{rotulo}</span>'
        f"<b>{dato}</b></div>"
    )


def etiqueta(numero: int, pedido: dict, sin_remitente: bool = False, remitente: tuple = REMITENTE) -> str:
    modelos = pedido.get("modelos") or []
    if isinstance(modelos, str):
        modelos = [modelos]
    lineas = "".join(f"<p>{texto(m)}</p>" for m in modelos)
    cargado = len(modelos) >= 3 or len(str(pedido.get("direccion") or "")) > 45
    denso = " denso" if cargado else ""
    web = bool(pedido.get("pedido"))
    rotulo, valor = ("PEDIDO", texto(pedido["pedido"])) if web else ("N°", numero)
    return f"""
<section class="etiqueta{denso}"><div class="marco">
  <div class="datos">
  {"" if sin_remitente else f'''<div class="cabecera">
    <div class="numero{' web' if web else ''}"><span class="rotulo">{rotulo}</span><b>{valor}</b></div>
    <div class="remitente">
      <span class="rotulo">REMITENTE</span>
      <b>{texto(remitente[0])}</b><p>{texto(remitente[1])}</p><p>{texto(remitente[2])}</p>
    </div>
  </div>'''}
  {campo("DESTINATARIO", pedido.get("nombre"), "nombre")}
  <div class="par">{campo("RUT", pedido.get("rut"))}{campo("FONO", pedido.get("fono"))}</div>
  {campo("COMUNA", pedido.get("comuna"))}
  {campo("DIRECCIÓN", pedido.get("direccion"))}
  {campo("CORREO", pedido.get("correo"), "correo")}
  <div class="envio"><span class="rotulo">ENVÍO</span><b>{texto(pedido.get("envio"))}</b></div>
  </div>
  {f'<div class="modelo"><span class="rotulo">MODELO</span>{lineas}</div>' if modelos else ''}
</div></section>"""


def construir_html(
    pedidos: list, desde: int, ancho: float, alto: float, sin_remitente: bool = False,
    remitente: tuple = REMITENTE,
) -> str:
    etiquetas = [etiqueta(desde + i, p, sin_remitente, remitente) for i, p in enumerate(pedidos)]
    css = CSS.replace("ANCHO", f"{ancho:g}").replace("ALTO", f"{alto:g}")
    return (
        '<!doctype html><html lang="es"><head><meta charset="utf-8">'
        f"<title>Etiquetas de envío</title><style>{css}</style></head>"
        f'<body>{"".join(etiquetas)}</body></html>'
    )


def main() -> int:
    parser = argparse.ArgumentParser(description="Etiquetas de envío para impresora térmica")
    parser.add_argument("json", type=Path, help="archivo JSON con la lista de pedidos")
    parser.add_argument("--desde", type=int, default=1, help="número de la primera etiqueta")
    parser.add_argument("--ancho", type=float, default=ANCHO_MM, help="ancho de la etiqueta en mm")
    parser.add_argument("--alto", type=float, default=ALTO_MM, help="alto de la etiqueta en mm")
    parser.add_argument("--sin-remitente", action="store_true",
                        help="sin el cuadro de N° y remitente: solo los datos del destinatario")
    parser.add_argument("--remitente", type=Path, help="JSON con nombre, rut y contacto del remitente")
    parser.add_argument("--html", action="store_true", help="deja también el .html (para revisarlo o imprimir a mano)")
    parser.add_argument("--salida", type=Path, default=SALIDA, help="carpeta de salida")
    args = parser.parse_args()

    pedidos = json.loads(args.json.read_text(encoding="utf-8"))
    if not isinstance(pedidos, list) or not pedidos:
        print("El JSON no trae pedidos.", file=sys.stderr)
        return 1

    remitente = REMITENTE
    if args.remitente:
        r = json.loads(args.remitente.read_text(encoding="utf-8"))
        remitente = (r.get("nombre", ""), r.get("rut", ""), r.get("contacto", ""))

    args.salida = args.salida.resolve()
    args.salida.mkdir(parents=True, exist_ok=True)
    hasta = args.desde + len(pedidos) - 1
    if all(p.get("pedido") for p in pedidos):
        rango = "pedido-" + "-".join(str(p["pedido"]) for p in pedidos)
    else:
        rango = f"{args.desde}-{hasta}"
    base = args.salida / f"etiquetas-{date.today().isoformat()}-{rango}"
    pagina = base.with_suffix(".html")
    pdf = base.with_suffix(".pdf")
    pagina.write_text(
        construir_html(pedidos, args.desde, args.ancho, args.alto, args.sin_remitente, remitente),
        encoding="utf-8",
    )

    subprocess.run(
        [buscar_chrome(), "--headless", "--disable-gpu", "--no-pdf-header-footer",
         f"--print-to-pdf={pdf}", pagina.as_uri()],
        check=True, capture_output=True, timeout=60,
    )
    if not args.html:
        pagina.unlink()
    print(f"{len(pedidos)} etiquetas → {pdf}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
