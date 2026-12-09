#!/usr/bin/env python3
"""Portadas 4:3 (1600x1200) para el portafolio, compuestas en Chrome.

Las portadas viejas se dibujaban con PIL: un rectangulo negro de 14 px pegado
alrededor de la captura. A tamano tarjeta eso se lee como un marco de carton:
bisel grueso y uniforme, sin canto metalico, sin brillo, y dos aparatos con
sombras de intensidad distinta.

Aqui el aparato es CSS sobre un lienzo de 1600x1200 y la captura va dentro de
la pantalla con su proporcion exacta (390x844), asi que no se deforma.

  python3 cover.py moviles salida.jpg captura1.png [captura2.png ...]
  python3 cover.py ventana salida.jpg escritorio.png [movil.png]

Opcional:
  --fondo "#f8f3ec,#e9dfd0"  degradado del lienzo (un solo color = plano)
  --estilo limpio|marco      limpio: captura redondeada, sin carcasa ni borde (defecto)
                             marco: telefono con canto metalico
  --alto 980                 alto de cada telefono en px del lienzo
  --banda 5 --bisel 5        canto metalico y bisel negro, en px
  --isla                     dibuja la isla dinamica (por defecto NO: tapa
                             la cabecera del sitio, que no trae barra de estado)
  --rotar -3,2               grados por telefono (leve, opcional)
"""
import argparse
import base64
import os
import shutil
import subprocess
import sys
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
<html><head><meta charset="utf-8">
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{ width: {ancho}px; height: {alto_lienso}px; overflow: hidden; }}
  body {{
    background-color: {fondo_color};
    background-image: {fondo};
    display: flex; align-items: center; justify-content: center;
    gap: {gap}px;
    font-family: -apple-system, "Inter Tight", "Helvetica Neue", Arial, sans-serif;
  }}
  /* ---------- telefono con canto metalico ---------- */
  .phone {{ flex: 0 0 auto; transform: rotate(var(--rot, 0deg)) scale(var(--k)); }}
  .frame {{
    position: relative;
    padding: {banda}px;
    border-radius: 70px;
    /* canto: plata clara arriba-izquierda, sombra abajo-derecha */
    background:
      linear-gradient(155deg,
        #f4f5f7 0%, #cfd2d8 10%, #9aa0a8 22%, #6e747c 40%,
        #565c64 52%, #737a82 66%, #a8aeb6 80%, #dfe2e7 92%, #f7f8fa 100%);
    box-shadow:
      inset 0 1px 0 rgba(255,255,255,.75),
      inset 0 -1px 0 rgba(0,0,0,.35);
  }}
  .frame::after {{ /* junta negra entre canto y bisel */
    content: ""; position: absolute; inset: {banda}px;
    border-radius: 66px; pointer-events: none;
    box-shadow: inset 0 0 0 1.5px rgba(0,0,0,.92);
  }}
  .body {{
    position: relative;
    padding: {bisel}px;
    border-radius: 66px;
    background: #0a0a0c;
    box-shadow: inset 0 0 0 1px #000;
  }}
  .screen {{
    position: relative; width: 390px; height: 844px;
    border-radius: {radio}px; overflow: hidden; background: #fff;
  }}
  .screen img {{ width: 100%; height: 100%; object-fit: cover; display: block; }}
  .screen::after {{ /* cristal: brillo tenue en diagonal, no lava el contenido */
    content: ""; position: absolute; inset: 0; pointer-events: none;
    background: linear-gradient(128deg,
      rgba(255,255,255,.10) 0%, rgba(255,255,255,.035) 26%,
      rgba(255,255,255,0) 48%, rgba(255,255,255,0) 100%);
  }}
  .island {{
    position: absolute; z-index: 4; top: 13px; left: 50%; transform: translateX(-50%);
    width: 118px; height: 34px; border-radius: 17px; background: #000;
  }}
  .island::after {{
    content: ""; position: absolute; right: 10px; top: 50%; transform: translateY(-50%);
    width: 11px; height: 11px; border-radius: 50%;
    background: radial-gradient(circle at 35% 30%, #33384a 0%, #0a0a10 60%, #14141a 100%);
  }}
  /* ---------- variante limpia ---------- */
  .bare .frame {{ background: none; padding: 0; box-shadow: none; }}
  .bare .frame::after {{ display: none; }}
  .bare .body {{ padding: 0; background: none; box-shadow: none; }}
  .bare .screen {{
    border-radius: 30px;
    /* tres capas: contacto, media y ambiente. La mas lejana termina 60 px
       por debajo de la pantalla, asi que el lienzo necesita ese aire. */
    box-shadow:
      0 1px 2px rgba(48,36,22,.06),
      0 10px 20px rgba(48,36,22,.09),
      0 24px 44px rgba(48,36,22,.12);
  }}
  .bare.con-borde .screen {{ box-shadow: 0 0 0 1px rgba(30,24,18,.10), inset 0 0 0 1px rgba(255,255,255,.5),
      0 1px 2px rgba(48,36,22,.05), 0 8px 18px rgba(48,36,22,.07), 0 26px 46px rgba(48,36,22,.10); }}
  .bare .island {{ display: none; }}
  .bare.sombras .phone {{ filter: none; }}
  .sombras .phone {{ filter:
      drop-shadow(0 10px 14px rgba(52,38,22,.10))
      drop-shadow(0 30px 50px rgba(52,38,22,.12))
      drop-shadow(0 60px 90px rgba(52,38,22,.07)); }}
  /* ---------- ventana de navegador ---------- */
  .win {{
    border-radius: 14px; overflow: hidden; background: #fff;
    box-shadow:
      0 0 0 1px rgba(24,18,12,.09),
      0 10px 18px rgba(52,38,22,.08),
      0 36px 60px rgba(52,38,22,.12);
  }}
  .bar {{
    height: 36px; display: flex; align-items: center; gap: 8px;
    padding: 0 14px; background: #f2f0ed; border-bottom: 1px solid rgba(24,18,12,.06);
  }}
  .dot {{ width: 10px; height: 10px; border-radius: 50%; }}
  .d1 {{ background: #ff5f57; }} .d2 {{ background: #febc2e; }} .d3 {{ background: #28c840; }}
  .url {{
    flex: 1; height: 21px; margin-left: 8px; border-radius: 11px;
    background: #fff; box-shadow: inset 0 0 0 1px rgba(24,18,12,.07);
    font-size: 11px; line-height: 21px; padding: 0 11px; color: #6f6963;
  }}
  .win img {{ display: block; width: 100%; height: auto; }}
</style></head>
<body class="{clase}">
{contenido}
</body></html>
"""


def data_uri(path):
    ext = os.path.splitext(path)[1].lower().lstrip(".") or "png"
    ext = "jpeg" if ext in ("jpg", "jpeg") else ext
    with open(path, "rb") as fh:
        return "data:image/%s;base64,%s" % (ext, base64.b64encode(fh.read()).decode())


def phone(src, isla=False, rot=0.0, escala=1.0):
    isla_html = '<div class="island"></div>' if isla else ""
    return f"""<div class="phone" style="--rot:{rot}deg; --k:{escala}">
  <div class="frame"><div class="body">
    <div class="screen"><img src="{data_uri(src)}">{isla_html}</div>
  </div></div></div>"""


def ventana(src, dominio, ancho=1180):
    return f"""<div class="win" style="width:{ancho}px"><div class="bar">
  <span class="dot d1"></span><span class="dot d2"></span><span class="dot d3"></span>
  <span class="url">{dominio}</span></div><img src="{data_uri(src)}"></div>"""


def render(html, salida):
    if not CHROME:
        sys.exit("No encuentro Chrome. Definí CHROME_BIN.")
    tmp = tempfile.mkdtemp(prefix="cover-", dir=os.environ.get("TMPDIR", "/tmp"))
    ruta = os.path.join(tmp, "cover.html")
    with open(ruta, "w", encoding="utf-8") as fh:
        fh.write(html)
    png = os.path.join(tmp, "shot.png")
    subprocess.run([
        CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars",
        "--no-sandbox", "--disable-dev-shm-usage", "--force-color-profile=srgb",
        "--force-device-scale-factor=2", f"--window-size={ANCHO},{ALTO}",
        "--virtual-time-budget=5000", f"--screenshot={png}", "file://" + ruta,
    ], check=True, capture_output=True, timeout=120)
    from PIL import Image
    im = Image.open(png).convert("RGB")
    if im.size != (ANCHO, ALTO):
        im = im.resize((ANCHO, ALTO), Image.LANCZOS)
    os.makedirs(os.path.dirname(os.path.abspath(salida)), exist_ok=True)
    if salida.lower().endswith((".jpg", ".jpeg")):
        im.save(salida, "JPEG", quality=90, optimize=True, progressive=True)
    else:
        im.save(salida, "PNG", optimize=True)
    shutil.rmtree(tmp, ignore_errors=True)
    print(f"{salida} {ANCHO}x{ALTO} {round(os.path.getsize(salida)/1024)} KB")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("modo", choices=["moviles", "ventana"])
    ap.add_argument("salida")
    ap.add_argument("imagenes", nargs="+")
    ap.add_argument("--fondo", default="#f8f3ec,#e9dfd0")
    ap.add_argument("--estilo", choices=["limpio", "marco"], default="limpio")
    ap.add_argument("--alto", type=int, default=920)
    ap.add_argument("--borde", action="store_true",
                    help="fino anillo de 1 px en la variante limpia (por defecto no hay)")
    ap.add_argument("--gap", type=int, default=72)
    ap.add_argument("--banda", type=int, default=5)
    ap.add_argument("--bisel", type=int, default=5)
    ap.add_argument("--isla", action="store_true")
    ap.add_argument("--rotar", default="")
    ap.add_argument("--dominio", default="")
    a = ap.parse_args()

    colores = [c.strip() for c in a.fondo.split(",")]
    if len(colores) == 1:
        colores.append(colores[0])
    fondo = f"radial-gradient(115% 85% at 50% 10%, {colores[0]} 0%, {colores[1]} 100%)"

    clase = "sombras" + (" bare" if a.estilo == "limpio" else "")
    if a.estilo == "limpio" and a.borde:
        clase += " con-borde"
    grados = [float(g) for g in a.rotar.split(",")] if a.rotar else []

    if a.modo == "moviles":
        # el telefono dibujado mide (390 + 2*(banda+bisel)) por (844 + 2*(banda+bisel))
        alto_natural = 844 + 2 * (a.banda + a.bisel)
        k = a.alto / alto_natural
        phones = []
        for i, r in enumerate(a.imagenes):
            rot = grados[i] if i < len(grados) else 0.0
            phones.append(phone(r, a.isla, rot, k))
        contenido = "\n".join(phones)
        css_extra = ""
    else:
        desk, *resto = a.imagenes
        alto_natural = 844 + 2 * (a.banda + a.bisel)
        k = 0.74 * a.alto / alto_natural
        contenido = ventana(desk, a.dominio or os.path.basename(desk))
        css_extra = ""
        if resto:
            clase += " superpuesto"
            css_extra = (
                "body{position:relative}"
                ".superpuesto .win{margin-right:150px;margin-bottom:56px}"
                f".superpuesto .phone{{position:absolute;right:110px;bottom:70px;--k:{k:.5f}}}"
            )
            contenido += "\n" + phone(resto[0], a.isla, 0.0, k)

    html = HTML.format(
        ancho=ANCHO, alto_lienso=ALTO, fondo=fondo, fondo_color=colores[1], gap=a.gap,
        clase=clase, contenido=contenido,
        banda=a.banda, bisel=a.bisel, radio=52 - a.bisel,
    ).replace("</style>", css_extra + "\n</style>")
    render(html, a.salida)


if __name__ == "__main__":
    main()
