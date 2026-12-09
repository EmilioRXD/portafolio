#!/usr/bin/env python3
"""Tarjetas de consola para la ficha de Hermes.

El proyecto no tiene una web que fotografiar: lo que hay es el agente. Estas
tarjetas muestran su estado real (skills, cron, una sesión) en un lienzo
monoespaciado, sin inventar una interfaz que no existe.

  python3 consola.py estado salida.jpeg --lineas lineas.txt
  python3 consola.py portada salida.jpg --lineas lineas.txt

Cada línea del archivo puede empezar con una marca:
  `$ `  comando (verde)   `# `  comentario (gris)   `> `  resultado (blanco)
  `+ `  ok (verde tenue)  `- `  aviso (ámbar)
"""
import argparse
import html
import os
import shutil
import subprocess
import tempfile

CHROME = os.environ.get("CHROME_BIN") or next(
    (p for p in (
        "/opt/hermes/tools/chromium-1208/chrome-linux64/chrome",
        shutil.which("chromium") or "",
        shutil.which("google-chrome") or "",
    ) if p and os.path.exists(p)),
    None,
)

BASE = """<!doctype html>
<html><head><meta charset="utf-8"><style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{ width: {W}px; height: {H}px; overflow: hidden; }}
  body {{
    background-color: {fondo2};
    background-image: radial-gradient(120% 90% at 50% 8%, {fondo} 0%, {fondo2} 100%);
    display: flex; align-items: center; justify-content: center;
    font-family: -apple-system, "Inter Tight", "Helvetica Neue", Arial, sans-serif;
  }}
  .card {{
    width: {ancho}px;
    background: #0d1117;
    border-radius: 18px;
    padding: {pad}px {pad}px;
    box-shadow:
      0 1px 2px rgba(40,30,20,.10),
      0 18px 34px rgba(40,30,20,.12),
      0 44px 70px rgba(40,30,20,.10);
    border: 1px solid rgba(255,255,255,.06);
  }}
  .top {{ display:flex; align-items:baseline; gap:10px; padding-bottom:{pad2}px; border-bottom:1px solid rgba(255,255,255,.07); margin-bottom:{pad2}px; }}
  .marca {{ font: 600 {marca}px/1 -apple-system,Arial,sans-serif; color:#e8e6e3; letter-spacing:.02em; }}
  .sub {{ font: 400 {sub}px/1 -apple-system,Arial,sans-serif; color:#a8b3bf; }}
  pre {{
    font-family: "DejaVu Sans Mono", "SF Mono", Menlo, monospace;
    font-size: {mono}px; line-height: {lh}px; color:#c9d1d9; white-space: pre;
  }}
  .c {{ color:#3fb98f; }}      /* comando */
  .m {{ color:#8b949e; }}      /* comentario */
  .r {{ color:#e6edf3; }}      /* resultado */
  .k {{ color:#c9d1d9; }}
  .w {{ color:#d8a657; }}      /* aviso */
  .sep {{ color:#30363d; }}
</style></head><body><div class="card">
  <div class="top"><span class="marca">{titulo}</span><span class="sub">{subtitulo}</span></div>
  <pre>{cuerpo}</pre>
</div></body></html>
"""


def clases(linea):
    marca = {"$": "c", "#": "m", ">": "r", "+": "c", "-": "w"}.get(linea[:2].strip())
    if linea.startswith(("$ ", "# ", "> ", "+ ", "- ")):
        texto = linea[2:]
    else:
        marca, texto = "k", linea
    texto = html.escape(texto)
    if marca == "m":
        texto = texto.replace("—", '<span class="sep">—</span>')
    return f'<span class="{marca}">{texto}</span>'


def render(cuerpo, salida, W, H, fondo, fondo2, ancho, pad, pad2, mono, lh, titulo, subtitulo, marca, sub):
    def fmt(t):
        return t.format(W=W, H=H, fondo=fondo, fondo2=fondo2, ancho=ancho, pad=pad, pad2=pad2,
                        mono=mono, lh=lh, titulo=titulo, subtitulo=subtitulo, marca=marca, sub=sub,
                        cuerpo=cuerpo)
    # el CSS usa llaves dobles; se deshacen al formatear
    html_doc = fmt(BASE).replace("{{", "{").replace("}}", "}")
    tmp = tempfile.mkdtemp(prefix="consola-", dir=os.environ.get("TMPDIR", "/tmp"))
    ruta = os.path.join(tmp, "c.html")
    open(ruta, "w", encoding="utf-8").write(html_doc)
    png = os.path.join(tmp, "s.png")
    subprocess.run([
        CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--no-sandbox",
        "--disable-dev-shm-usage", "--force-color-profile=srgb",
        "--force-device-scale-factor=2", f"--window-size={W},{H}",
        "--virtual-time-budget=4000", f"--screenshot={png}", "file://" + ruta,
    ], check=True, capture_output=True, timeout=90)
    from PIL import Image
    im = Image.open(png).convert("RGB")
    if im.size != (W, H):
        im = im.resize((W, H), Image.LANCZOS)
    os.makedirs(os.path.dirname(os.path.abspath(salida)), exist_ok=True)
    if salida.lower().endswith((".jpg", ".jpeg")):
        im.save(salida, "JPEG", quality=90, optimize=True, progressive=True)
    else:
        im.save(salida, "PNG", optimize=True)
    shutil.rmtree(tmp, ignore_errors=True)
    print(f"{salida} {W}x{H} {round(os.path.getsize(salida)/1024)} KB")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tipo", choices=["portada", "tarjeta"])
    ap.add_argument("salida")
    ap.add_argument("--lineas", required=True)
    ap.add_argument("--titulo", default="hermes")
    ap.add_argument("--subtitulo", default="agente personal")
    ap.add_argument("--fondo", default="#f9f2e3")
    ap.add_argument("--fondo2", default="#e6d5b3")
    a = ap.parse_args()

    lineas = [l for l in open(a.lineas, encoding="utf-8").read().split("\n") if l.strip() != ""]
    cuerpo = "\n".join(clases(l) for l in lineas)

    if a.tipo == "portada":
        render(cuerpo, a.salida, 1600, 1200, a.fondo, a.fondo2, 1180, 44, 22,
               34, 52, a.titulo, a.subtitulo, 40, 20)
    else:
        render(cuerpo, a.salida, 1600, 980, a.fondo, a.fondo2, 1400, 40, 20,
               26, 40, a.titulo, a.subtitulo, 30, 17)


if __name__ == "__main__":
    main()
