---
title: Baknos · Tarjeta de fidelidad digital
category: Aplicación Web · En producción
date: 2026
image: public/projects/pic-5.jpg
tags: Node.js, Docker, PWA, Traefik, Cloudflare
demo: https://baknos.beauty
---

**El reto:** El salón llevaba la fidelización en tarjetas de cartón: se perdían, nadie sabía cuántas visitas llevaba un cliente y el dueño no tenía forma de saber qué estilista traía clientes nuevos ni cuántos premios quedaban por entregar.

**Mi enfoque:** Construí una aplicación web de una sola pieza en Node.js, sin framework de front, para que todo el equipo la use desde el móvil sin instalar nada. Cada estilista tiene su link propio con QR descargable en alta resolución, y todo cliente que se registra por ese link queda asociado a él. La tarjeta tiene 10 casillas y arranca con 3 sellos de regalo, configurables: el cliente muestra su código, el estilista lo escanea con la cámara, entra con su PIN y suma el sello. Al llegar a 10 el botón cambia a «Canjear premio» y la tarjeta vuelve a cero. El panel del dueño resume clientes, sellos del mes, premios por canjear, equipo activo, clientes por estilista y sellos de los últimos 14 días. Los datos viven en un JSON con escritura atómica y respaldo, las sesiones van firmadas y el contenedor corre sin privilegios, con healthcheck y una sola réplica para no pisar el estado.

**El resultado:** En producción en https://baknos.beauty, con dominio propio y HTTPS, desplegada como contenedor Docker detrás de Traefik y con copia diaria automática de los datos. Funciona como PWA: el cliente guarda la tarjeta en el teléfono y la abre como una app.

@image src="public/media/project-05/panel.jpg" desc="Panel del dueño: clientes, sellos del mes, premios por canjear, equipo activo y los sellos de los últimos 14 días"

@image src="public/media/project-05/equipo.jpg" desc="Vista del estilista: su link y su QR, su actividad del mes y sus clientes con el botón para sellar"

@image src="public/media/project-05/tarjeta.jpg" desc="La tarjeta del cliente: 10 casillas, el código que escanea el estilista y el premio al completarlas"

@image src="public/media/project-05/entrar.jpg" desc="Un solo acceso para los tres roles: el servidor decide si es dueño, estilista o cliente"
