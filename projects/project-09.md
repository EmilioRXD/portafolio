---
title: Hermes · agente personal de IA
category: Agente de IA · Uso interno
date: 2026
image: public/projects/pic-9.jpg
tags: Hermes Agent, Nous Research, Docker, Telegram, Linux, Automatización
---

**El reto:** Iba de proyecto en proyecto con los despliegues, las capturas, los informes y los recordatorios en la cabeza y en conversaciones sueltas. Lo que necesitaba no era otro chat que contestara preguntas, sino algo que **ejecutara**: entrar al servidor, editar el archivo, levantar el contenedor, sacar la captura y avisarme cuando estuviera hecho.

**Mi enfoque:** Instalé Hermes (Nous Research) en un VPS propio, en Docker, y le di lo que hace falta para trabajar de verdad. El mismo agente atiende por Telegram y por una interfaz web, y detrás tiene cinco cosas que importan más que el modelo:

**Memoria:** hechos estables que se cargan en cada sesión —dónde vive cada proyecto, qué rama se usa, qué puerto está publicado, que el servidor está en otra zona horaria y hay que corregir las fechas al programar—.

**Skills:** un centenar de procedimientos escritos (106 entre activos y archivados) para componer una portada, desplegar en Dokploy, armar un informe o revisar un catálogo. Se cargan solo cuando la tarea los pide, en vez de gastar contexto en todo.

**Tareas programadas:** 6 cron jobs (búsqueda de ofertas, informes, auditorías de un cliente), hoy con una activa. Corren sin que yo abra nada y entregan el resultado por Telegram.

**Herramientas:** shell en el servidor, un navegador real manejado por CDP para capturar y verificar en pantalla, subagentes para programar, voz sintetizada para responder también en audio, y correo o WhatsApp cuando la tarea lo pide.

**Aislamiento:** no hay nada expuesto a internet. El firewall solo acepta la red privada de Tailscale, y las previsualizaciones de las webs viven en un rango de puertos que solo veo yo.

La regla que le puse es la misma que me sirve a mí: **trabaja en la rama de trabajo, verifica con evidencia y no publica nada sin que yo lo autorice**. Un merge a producción o un despliegue los apruebo yo; el resto —leer, capturar, comparar, escribir, probar— lo hace solo y me trae el resultado con la URL o la captura.

**El resultado:** Hoy no abro una terminal para pedir un cambio. Le escribo por Telegram qué quiero, y vuelve con la URL de preview, la captura de cómo se ve y el resumen de qué tocó. Cuando algo falla lo diagnostica antes de que yo pregunte: la franja blanca que dejaba Chrome al pintar un degradado, el emoji que salía como cuadrado porque faltaba la fuente, el formulario que mostraba un error en la captura. Este portafolio, sus portadas y sus galerías los mantiene él.

@image src="public/media/project-09/skills.jpg" desc="Lo que sabe hacer: 106 procedimientos repartidos en 21 áreas, que se cargan solo cuando la tarea los pide"

@image src="public/media/project-09/cron.jpg" desc="Lo que hace solo: las tareas programadas, con su horario y su estado"

@image src="public/media/project-09/sesion.jpg" desc="Una sesión real: el pedido, lo que ejecutó, la verificación en píxeles y el commit"
