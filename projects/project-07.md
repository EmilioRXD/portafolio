---
title: VALENNA · Catálogo de boutique
category: Catálogo digital · En producción
date: 2026
image: public/projects/pic-7.jpg
tags: Nuxt 4, Fastify, Cloudflare R2, PWA, WhatsApp
demo: https://valenna.website
---

**El reto:** Repetir la tienda para una segunda marca sin volver a pagar el desarrollo: mismo flujo de venta por WhatsApp, otra identidad visual, otro catálogo y otro dominio.

**Mi enfoque:** Reutilicé el motor del catálogo, separé la marca (tipografía, paleta, tono) y cambié la capa de imágenes: las fotos ya no viven en el servidor sino en un bucket de Cloudflare R2, así el catálogo carga rápido y el disco del VPS no crece con cada prenda. Se mantiene el panel de administración, la PWA y el cierre del pedido por WhatsApp sin guardar datos personales.

**El resultado:** En producción en https://valenna.website con su propio dominio y HTTPS. Dos tiendas funcionando sobre la misma base de código, cada una con su catálogo administrado por su dueña.

@image src="public/media/project-07/catalogo.jpg" desc="El catálogo en el teléfono: buscador, filtros y cada prenda con su precio y sus tallas"

@image src="public/media/project-07/ficha.jpg" desc="Ficha de producto: talla, colores disponibles y el botón que abre WhatsApp con el pedido ya escrito"

@image src="public/media/project-07/medidas.jpg" desc="Guía de medidas con la tabla de tallas en centímetros"
