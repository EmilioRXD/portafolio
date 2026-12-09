#!/usr/bin/env python3
"""Convierte las capturas de galería a JPEG listo para el portafolio.

Las capturas del navegador salen a 1170x2532 en PNG (0,7-2,4 MB). En la
galería se ven a ~340 px de ancho en escritorio, así que un JPEG de 1170 px
de ancho a q88 alcanza y sobra: mismo detalle al doble de zoom, 70-200 KB.

  python3 galeria.py capturas/baknos-panel.png public/media/project-05/panel.jpg
"""
import os
import sys

from PIL import Image

ANCHO_MAX = 1170


def convertir(origen, destino, ancho_max=ANCHO_MAX):
    im = Image.open(origen).convert("RGB")
    if im.width > ancho_max:
        alto = round(im.height * ancho_max / im.width)
        im = im.resize((ancho_max, alto), Image.LANCZOS)
    os.makedirs(os.path.dirname(os.path.abspath(destino)), exist_ok=True)
    im.save(destino, "JPEG", quality=88, optimize=True, progressive=True)
    print(f"{destino} {im.width}x{im.height} {round(os.path.getsize(destino)/1024)} KB")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    convertir(sys.argv[1], sys.argv[2])
