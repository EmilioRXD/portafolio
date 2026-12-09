#!/usr/bin/env python3
"""Portada de marca para la ficha de Hermes: el icono, sin capturas.

El proyecto no tiene una web que fotografiar, así que la portada usa la marca
(el caduceo sobre el azul de Hermes) sobre el mismo fondo cálido de las otras
tarjetas, para que no desentone en la rejilla.

  python3 marca.py salida.jpg [--icono ruta.png] [--titulo Hermes] [--bajada "..."]
"""
import argparse
import base64
import os
import shutil
import subprocess
import tempfile

ANCHO, ALTO = 1600, 1200
CHROME = os.environ.get("CHROME_BIN") or next(
    (p for p in (
        "/opt/hermes/tools/chromium-1208/chrome-linux64/chrome",
        shutil.which("chromium") or "",
        shutil.which("google-chrome") or "",
    ) if p and os.path.exists(p)),
    None,
)

HTML = """<!doctype html>
<html><head><meta charset="utf-8"><style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{ width: {W}px; height: {H}px; overflow: hidden; }}
  body {{
    background-color: {fondo2};
    background-image: radial-gradient(115% 85% at 50% 12%, {fondo} 0%, {fondo2} 100%);
    display: flex; flex-direction: column; align-items: center; justify-content: center;
    gap: 54px;
    font-family: -apple-system, "Inter Tight", "Helvetica Neue", Arial, sans-serif;
  }}
  .icono {{
    width: {lado}px; height: {lado}px; display: block;
    border-radius: {radio}px;
    filter: drop-shadow(0 2px 6px rgba(40,30,20,.10))
            drop-shadow(0 18px 34px rgba(40,30,20,.16))
            drop-shadow(0 40px 70px rgba(40,30,20,.10));
  }}
  .ilustracion {{
    width: {lado}px; height: auto; display: block;
  }}
  .texto {{ text-align: center; }}
  h1 {{
    font: 600 {tam}px/1 -apple-system, "Inter Tight", Arial, sans-serif;
    letter-spacing: -.02em; color: {tinta}; margin: 0;
  }}
  p {{
    margin-top: 14px;
    font: 400 {sub}px/1 -apple-system, "Inter Tight", Arial, sans-serif;
    color: {subcolor}; letter-spacing: .02em;
  }}
</style></head><body>
  <img class="{clase}" src="{icono}">
  <div class="texto"><h1>{titulo}</h1><p>{bajada}</p></div>
</body></html>
"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("salida")
    ap.add_argument("--icono", default="/opt/hermes-webui/static/favicon-512.png")
    ap.add_argument("--ilustracion", default="",
                    help="dibujo en blanco y negro: se le quita el fondo blanco")
    ap.add_argument("--titulo", default="Hermes")
    ap.add_argument("--bajada", default="agente personal de IA")
    ap.add_argument("--lado", type=int, default=340)
    ap.add_argument("--tam", type=int, default=92)
    ap.add_argument("--sub", type=int, default=34)
    ap.add_argument("--fondo", default="#f9f2e3")
    ap.add_argument("--fondo2", default="#e6d5b3")
    ap.add_argument("--tinta", default="#1b2430")
    ap.add_argument("--sub-color", default="#6b6157")
    a = ap.parse_args()

    tmp = tempfile.mkdtemp(prefix="marca-", dir=os.environ.get("TMPDIR", "/tmp"))

    if a.ilustracion:
        # La ilustración viene en blanco y negro sobre fondo blanco (que no es
        # 255 puro, trae un gris de 252-253). Se pasa todo lo que esté por
        # encima de 248 a alfa 0: si no, el blanco deja un rectángulo tenue
        # sobre el crema.
        from PIL import Image
        im = Image.open(a.ilustracion).convert("RGB")
        alfa = im.convert("L").point(lambda v: 0 if v >= 248 else 255 - v)
        tinta = Image.new("RGBA", im.size, (18, 16, 14, 0))
        tinta.putalpha(alfa)
        ruta_png = os.path.join(tmp, "ilustracion.png")
        tinta.save(ruta_png)
        origen, radio, clase = ruta_png, 0, "ilustracion"
    else:
        origen, radio, clase = a.icono, round(a.lado * 0.225), "icono"

    with open(origen, "rb") as fh:
        uri = "data:image/png;base64," + base64.b64encode(fh.read()).decode()

    html = HTML.format(W=ANCHO, H=ALTO, fondo=a.fondo, fondo2=a.fondo2,
                       lado=a.lado, radio=radio, tam=a.tam, sub=a.sub,
                       clase=clase, titulo=a.titulo, bajada=a.bajada, icono=uri,
                       tinta=a.tinta, subcolor=a.sub_color)

    ruta = os.path.join(tmp, "p.html")
    open(ruta, "w", encoding="utf-8").write(html)
    png = os.path.join(tmp, "s.png")
    subprocess.run([
        CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--no-sandbox",
        "--disable-dev-shm-usage", "--force-color-profile=srgb",
        "--force-device-scale-factor=2", f"--window-size={ANCHO},{ALTO}",
        "--virtual-time-budget=4000", f"--screenshot={png}", "file://" + ruta,
    ], check=True, capture_output=True, timeout=90)

    from PIL import Image
    im = Image.open(png).convert("RGB")
    if im.size != (ANCHO, ALTO):
        im = im.resize((ANCHO, ALTO), Image.LANCZOS)
    os.makedirs(os.path.dirname(os.path.abspath(a.salida)), exist_ok=True)
    im.save(a.salida, "JPEG", quality=92, optimize=True, progressive=True)
    shutil.rmtree(tmp, ignore_errors=True)
    print(f"{a.salida} {ANCHO}x{ALTO} {round(os.path.getsize(a.salida)/1024)} KB")


if __name__ == "__main__":
    main()
