---
title: Hermes · mi agente personal de IA
category: Agente de IA · Uso diario
date: 2026
image: public/projects/pic-9.jpg
tags: Hermes Agent, IA, Docker, WhatsApp, Telegram, Linux
---

**El reto:** Tenía todo repartido entre el teléfono, las notas y la memoria: la web que había que actualizar, la captura que faltaba, el informe del lunes, el recordatorio que se me pasaba. Un chat que solo contesta preguntas no resuelve eso. Lo que necesitaba era algo que **hiciera**: que entrara al servidor, cambiara lo que hubiera que cambiar, lo revisara y me avisara cuando estuviera listo.

**Mi enfoque:** Instalé Hermes, un agente de inteligencia artificial, en un servidor propio. Vive ahí, no en la nube de una empresa, y atiende por WhatsApp y por Telegram: le escribo como le escribiría a una persona —«cambiame la portada», «mandame el informe del lunes», «¿cómo quedó el catálogo?»— y él abre el proyecto, hace el cambio, lo mira, lo comprueba y me manda la captura con el enlace.

Lo que lo hace distinto de un chat común:

**Se acuerda de todo.** Guarda lo importante de cada proyecto —dónde está, qué está publicado, qué quedó pendiente— y lo tiene presente cada vez que hablamos. No hay que explicarle el contexto dos veces, ni acordarse de en qué carpeta estaba cada cosa.

**Sabe hacer.** No improvisa: tiene decenas de procedimientos ya aprendidos para publicar una web, preparar las fotos de un catálogo, armar un informe, revisar que un formulario funcione. Los aplica cuando la tarea los pide, sin que yo tenga que indicarle los pasos.

**Trabaja solo.** Hay tareas que corren sin que yo abra nada —buscar ofertas de trabajo, preparar informes, revisar el estado de un cliente— y me llegan al teléfono cuando terminan.

**Cuida mis datos.** Las conversaciones, los recordatorios y los accesos viven en mi servidor, y el servidor solo acepta conexiones de mi red privada: nada de esto está expuesto a internet.

**No decide por mí.** Publicar en producción o borrar algo importante sigue siendo una decisión mía. Él prepara, verifica y me lo muestra; el último botón lo aprieto yo.

**El resultado:** Hoy no abro una terminal para pedir un cambio. Le escribo por WhatsApp qué quiero y vuelve con la URL, la captura de cómo se ve y el resumen de qué tocó. Cuando algo falla lo detecta antes de que yo pregunte: una franja blanca que dejaba el navegador al pintar un fondo, un emoji que salía como cuadrado porque faltaba la fuente, un formulario que mostraba un error justo en la foto. Este portafolio, sus portadas y sus galerías los mantiene él.

@image src="public/media/project-09/skills.jpg" desc="Lo que sabe hacer: decenas de procedimientos por área, y los aplica cuando la tarea los pide"

@image src="public/media/project-09/cron.jpg" desc="Lo que hace solo: tareas programadas que corren sin que yo abra nada"

@image src="public/media/project-09/sesion.jpg" desc="Una sesión real: el pedido, lo que ejecutó, la comprobación y el commit"
