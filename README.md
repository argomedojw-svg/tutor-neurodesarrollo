# Tutor de neurodesarrollo (DSM-5-TR)

Sitio estático para leer y estudiar el capítulo de trastornos del neurodesarrollo del DSM-5-TR (en español): lector, estudio por trastorno (tarjetas, opción múltiple, preguntas abiertas, viñetas), examen cronometrado y cuadros comparativos.

## Archivos del sitio
- `index.html`: la aplicación.
- `data.js`: preguntas y tarjetas (generado: `cat scripts/datos/data1.js … data5.js > data.js`).
- `chapter.json`: el capítulo dividido en 143 secciones (generado con `scripts/build_v3.py`).
- `cuadros.html`: cuadros comparativos (generado con `scripts/build_cuadros.py`).
- `lector-intro.js`: capa didáctica de la introducción del capítulo (subtítulos, términos clave, notas del tutor, autoevaluaciones y diagrama). No modifica el texto del DSM: se aplica sobre `chapter.json` al mostrarlo.
- `guias.js`: guía de lectura del tutor para cada trastorno (qué buscar al leer). Es texto propio, no del DSM; revísalo contra el capítulo.

## Herramientas de aprendizaje
- **Mezcla** (`#mezcla`): práctica intercalada de opción múltiple y casos de varias unidades, sin decir de qué trastorno es cada ítem hasta responder. Opción «solo diagnóstico diferencial».
- **Calibración**: antes de corregir una opción múltiple se pregunta la seguridad (adivinando, bastante, totalmente). Inicio muestra el porcentaje de aciertos por nivel. Se puede desactivar.
- **Mis errores** (`#errores`): fallos de opción múltiple (primero los cometidos con total seguridad), tarjetas «no la sabía», abiertas o casos calificados mal o parcial, y aciertos por adivinanza.
- **Lector por trastorno**: guía de lectura, barra de avance, 3 pre-preguntas antes de leer (con soluciones al final), tarjetas de autoevaluación tras las secciones que citan y recuadro de autoexplicación por sección.
- **Casos paso a paso**: las viñetas se revelan en 2 o 3 partes y piden una hipótesis en cada paso antes de la pregunta final. Se puede desactivar.

## Resaltador
En el lector, selecciona texto y elige un color (amarillo: idea clave, verde: criterio o dato, azul: ejemplo, rosa: duda o repasar). Los resaltados se guardan con el resto del progreso y se listan en "Mis resaltados", en el índice lateral.

## Cuentas de usuario
- Con `config.js` configurado (ver `SUPABASE.md`), cada usuario crea una cuenta y su avance se guarda en Supabase (`supabase/schema.sql`); lo ve en cualquier dispositivo.
- Con `config.js` vacío, el progreso se guarda solo en el navegador (localStorage).
- `vendor/supabase.js` es la librería oficial supabase-js (v2.120.1, licencia MIT en `vendor/supabase-LICENSE.txt`).

## Fuera de Claude
- La corrección automática de respuestas abiertas y el "Preguntar al tutor" usan Claude y no funcionan aquí; se muestra la respuesta modelo.

## Derechos
El texto del capítulo es material con derechos de autor de la American Psychiatric Association. Mantén el repositorio privado y el sitio protegido; es para estudio personal.

## Despliegue en Vercel
Importa este repositorio en Vercel (Framework: Other, sin comando de build, directorio raíz `/`). Cada push a `main` vuelve a desplegar.
