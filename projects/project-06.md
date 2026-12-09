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

@image src="public/media/project-06/home.jpg" desc="La portada: qué vende, cuántas piezas hay y el botón al catálogo"

@image src="public/media/project-06/categorias.jpg" desc="Categorías con el número de piezas de cada una y las destacadas de la semana"

@image src="public/media/project-06/catalogo.jpg" desc="El catálogo: filtros por categoría y talla, con la prenda y las tallas disponibles; el precio se consulta por WhatsApp"

@image src="public/media/project-06/ficha.jpg" desc="Ficha de producto: talla, color y el botón que abre WhatsApp con el pedido ya escrito"

@image src="public/media/project-06/medidas.jpg" desc="Guía de medidas con la tabla de tallas en centímetros"
