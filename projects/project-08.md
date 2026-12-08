---
title: NANOLOGIC · Catálogo de equipos
category: Catálogo digital · En desarrollo
date: 2026
image: public/projects/pic-8.png
tags: Nuxt 4, Fastify, PostgreSQL, Prisma, Cloudflare R2
---

**El reto:** Un negocio de computadoras y componentes vendía por catálogo de PDF y mensajes: sin búsqueda por especificaciones, sin stock visible y sin forma de que el dueño actualizara precios sin pedir ayuda.

**Mi enfoque:** Partí del motor del catálogo de boutique, ya probado en producción, y lo adapté al rubro de equipos: modelo de datos con categorías, marcas, 21 atributos técnicos (RAM, almacenamiento, procesador, gráfica) y configuraciones por equipo, para que el filtro «32 GB de RAM» devuelva solo lo que corresponde. La ficha muestra especificaciones, estado del equipo y precio en dólares; el panel permite dar de alta equipos, cambiar su estado y retirarlos, con código propio generado automáticamente. Las fotos van a Cloudflare R2 y el sitio se instala como PWA.

**El resultado:** Catálogo, ficha y panel terminados y probados —carga inicial de 5 categorías, 8 marcas y 12 equipos, y sin fallos de contraste en las vistas principales—. La marca y las fotos propias están en curso; la publicación queda para la última fase.

@image src="public/media/project-08/portada.png" desc="Portada del catálogo: equipos para trabajar, categorías y destacados"

@image src="public/media/project-08/catalogo.png" desc="Catálogo con equipos reales: modelo, condición (nuevo o reacondicionado) y precio en dólares"

@image src="public/media/project-08/marca.png" desc="Identidad NANOLOGIC, en la fase de cierre de marca"
