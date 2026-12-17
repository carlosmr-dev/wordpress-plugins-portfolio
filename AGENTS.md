# Instrucciones compartidas para ChatGPT y Claude

## Objetivo y alcance

Recuperar, revisar y mantener la colección WordPress de Carlos Martínez Romero, con un repositorio independiente por plugin y este catálogo común. Aumentar la utilidad, calidad, accesibilidad y adopción con cambios verificables.

## Antes de cambiar código

- Leer README.md, AUDIT.md, MAINTENANCE.md y el readme.txt del plugin.
- Comprobar `git status`; conservar cambios del usuario.
- Distinguir código publicado original, cambios preparados y versiones publicadas.
- Consultar documentación oficial de WordPress para comportamientos dependientes de versión.
- Mantener slug, identificadores de opciones y compatibilidad de actualización salvo migración explícita.
- No ejecutar plugins sobre webs reales para probarlos. Usar un entorno aislado.

## Desarrollo y seguridad

- Comprobar capacidades, nonces donde correspondan, validación de entradas, escape contextual y consultas preparadas.
- Añadir guardas de acceso directo cuando correspondan.
- Decisión expresa del propietario (17/12/2026): conservar la función de mostrar hashes de Show User Password. Esta es una excepción limitada a esa función. No copiar hashes reales a respuestas, logs, informes o exportaciones. No rediseñar esa función sin una nueva instrucción del propietario.
- Probar interacciones entre plugins que comparten revisiones o papelera y valores definidos en wp-config.php.
- No declarar `Tested up to` ni compatibilidad PHP sin pruebas que lo sustenten.
- Pruebas proporcionales al cambio; registrar resultados reales y limitaciones.
- Nunca guardar contraseñas, tokens, cookies, ZIP privados, bases de datos o logs con datos personales en Git.

## Traducciones

- Corregir primero la internacionalización y mantener un text domain coherente con el slug.
- Mantener placeholders, contexto, plurales y escape.
- Prioridad propuesta: inglés y español; después pt_BR, de_DE y fr_FR según demanda.
- No afirmar que una traducción está aprobada por WordPress.org si sigue pendiente de revisión.
- Las traducciones automáticas necesitan revisión competente antes de enviarlas a Translate WordPress.

## Publicación y continuidad

- Trabajar en ramas para cambios funcionales, con commits claros.
- Documentar problema, comportamiento final, pruebas y límites en cada propuesta de cambio.
- Publicar paquetes limpios sin .git, instrucciones de agentes, desarrollo, copias de seguridad o secretos.
- No publicar un plugin incompleto o sin validar. Actualizar versión, changelog y stable tag de forma coherente cuando se prepare una release.
- Al finalizar, actualizar el estado real y el próximo paso en el catálogo, sin marcar tareas pendientes como completadas.
- Este archivo es la referencia compartida; CLAUDE.md remite aquí para evitar instrucciones divergentes.
