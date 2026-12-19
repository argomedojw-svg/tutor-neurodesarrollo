# Tutor de neurodesarrollo (DSM-5-TR)

Sitio estático para leer y estudiar el capítulo de trastornos del neurodesarrollo del DSM-5-TR (en español): lector, estudio por trastorno (tarjetas, opción múltiple, preguntas abiertas, viñetas), examen cronometrado y cuadros comparativos.

## Archivos del sitio
- `index.html`: la aplicación.
- `data.js`: preguntas y tarjetas (generado: `cat scripts/datos/data1.js … data5.js > data.js`).
- `chapter.json`: el capítulo dividido en 143 secciones (generado con `scripts/build_v3.py`).
- `cuadros.html`: cuadros comparativos (generado con `scripts/build_cuadros.py`).
- `lector-intro.js`: capa didáctica de la introducción del capítulo (subtítulos, términos clave, notas del tutor, autoevaluaciones y diagrama). No modifica el texto del DSM: se aplica sobre `chapter.json` al mostrarlo.

## Resaltador
En el lector, selecciona texto y elige un color (amarillo: idea clave, verde: criterio o dato, azul: ejemplo, rosa: duda o repasar). Los resaltados se guardan con el resto del progreso y se listan en "Mis resaltados", en el índice lateral.

## Fuera de Claude
- El progreso se guarda solo en el navegador (localStorage), no en la cuenta.
- La corrección automática de respuestas abiertas y el "Preguntar al tutor" usan Claude y no funcionan aquí; se muestra la respuesta modelo.

## Derechos
El texto del capítulo es material con derechos de autor de la American Psychiatric Association. Mantén el repositorio privado y el sitio protegido; es para estudio personal.

## Despliegue en Vercel
Importa este repositorio en Vercel (Framework: Other, sin comando de build, directorio raíz `/`). Cada push a `main` vuelve a desplegar.
