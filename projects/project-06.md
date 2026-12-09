---
title: Sienna Store · Catálogo de boutique
category: Catálogo digital · En producción
date: 2026
image: public/projects/pic-6.jpg
tags: Nuxt 4, Fastify, PostgreSQL, Prisma, PWA
demo: https://sienna.scape.nexus
---

**El reto:** La boutique vendía por Instagram: cada consulta era un ida y vuelta de mensajes para saber talla, color y si quedaba, y el catálogo se desactualizaba cada vez que entraba mercancía nueva.

**Mi enfoque:** Hice un catálogo público con panel de administración. El front está en Nuxt 4 con Vue 3, TypeScript estricto, Tailwind 4 y Reka UI, instalable como PWA; la API va en Fastify con Prisma sobre PostgreSQL, validación con Zod y contraseñas con argon2. No hay checkout ni pasarela: la clienta arma el pedido y se abre WhatsApp con el mensaje listo, así que tampoco se guardan datos personales. El panel permite cargar prendas con fotos procesadas en el servidor, categorías, filtros y buscador, y la ficha incluye guía de medidas. La API no se publica: todo entra por las rutas del servidor del front.

**El resultado:** En producción en https://sienna.scape.nexus, con catálogo real, panel para que la dueña cargue y edite sin tocar código, y el pedido cerrando por WhatsApp.

@image src="public/media/project-06/desktop.png" desc="Portada del catálogo en escritorio: destacados, categorías y búsqueda"

@image src="public/media/project-06/movil.png" desc="La misma tienda en el teléfono, con la rejilla y los filtros adaptados"
