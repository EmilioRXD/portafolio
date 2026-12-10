---
title: VALENNA · Catálogo de boutique
category: Catálogo digital · En producción
date: 2026
image: public/projects/pic-7.jpg
tags: Nuxt 4, Fastify, Cloudflare R2, PWA, WhatsApp
demo: https://valenna.website
---

**El reto:** La boutique vendía por Instagram y cada consulta era un ida y vuelta de mensajes para saber talla, color y si la prenda quedaba; el catálogo se desactualizaba cada vez que entraba mercancía nueva.

**Mi enfoque:** Construí un catálogo público con panel de administración, con la identidad de la marca en tipografía, paleta y tono. Las fotos se guardan en Cloudflare R2, así el catálogo carga rápido y el disco del servidor no crece con cada prenda. Incluye categorías, filtros por talla, buscador y guía de medidas; el pedido se cierra por WhatsApp con el mensaje ya armado, sin checkout ni datos personales. Se instala en el teléfono como una app.

**El resultado:** En producción en https://valenna.website con su dominio propio y HTTPS. La dueña carga y edita prendas sin tocar código, y las clientas dejan de preguntar tallas por mensaje.

@image src="public/media/project-07/catalogo.jpg" desc="El catálogo en el teléfono: buscador, filtros y cada prenda con su precio y sus tallas"

@image src="public/media/project-07/ficha.jpg" desc="Ficha de producto: talla, colores disponibles y el botón que abre WhatsApp con el pedido ya escrito"

@image src="public/media/project-07/medidas.jpg" desc="Guía de medidas con la tabla de tallas en centímetros"
