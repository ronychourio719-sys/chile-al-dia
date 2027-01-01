# Fábrica de Chile al Día

Sitio: https://ronychourio719-sys.github.io/chile-al-dia/ (GitHub Pages, rama main).
Cada ejecución publica **como máximo 2 páginas nuevas** (o actualiza páginas existentes), de alta calidad.

## Receta
1. Crea `_build/paginas/<slug>.html` copiando la estructura de una página existente (cabecera de metadatos entre `<!-- -->`: titulo, corto, descripcion, seccion, icono, orden, resumen, actualizado).
   - `seccion`: vacaciones | calendarios | recetas | educacion | datos
   - El slug va en minúsculas, con guiones, sin tildes y con las palabras que la gente busca (por ejemplo, `receta-marraqueta-chilena.html`).
   - Usa `{{ACTUALIZADO}}` en el texto "Revisado el ...".
2. Si la página reemplaza una tarjeta "Muy pronto", quita esa tarjeta de `PROXIMAMENTE` en `_build/build.py`.
3. Ejecuta `python3 _build/build.py`. Revisa la página con Playwright a 390 px y 1280 px: sin errores de JavaScript, y que todo se lea bien.
4. Marca [x] en la cola y haz commit con el mensaje "Fábrica: agregar <página>".

## Reglas fijas
- Calidad antes que cantidad: cada página debe aportar datos útiles, una tabla, pasos o una lista propia. Nada de páginas casi iguales que solo cambian el nombre de la ciudad.
- Verifica los datos en la web (fuentes oficiales primero) y cita las fuentes con enlaces al final. Si no puedes verificar un dato, no lo publiques o escribe "confírmalo en la fuente oficial".
- No copies textos, fotos ni logos de otros sitios. Redacta con tus propias palabras. Usa solo emojis o imágenes propias.
- No inventes precios, horarios ni direcciones exactas. Remite a la página oficial.
- **Salud**: todavía NO se publica. Espera la aprobación de Rony. Cuando se haga: aviso de "información general, no reemplaza la consulta médica", fuentes MINSAL/OMS, sin dosis ni promesas.
- **Emergencias e incendios**: solo enlaza a SENAPRED, CONAF (130) y Bomberos (132). Nunca inventes rutas de evacuación.
- **Noticias, guerras y política**: todavía NO se publican.
- **Deportes**: las fechas y los rivales son hechos y se pueden publicar. No uses logos ni te presentes como sitio oficial. Indica las horas en hora de Chile continental.
- **Educación**: usa datos de mifuturo.cl, CNA (acreditación), DEMRE (PAES) y beneficiosestudiantiles.cl (becas y gratuidad). No hagas rankings inventados: di qué criterio se usa.
- ES5 en el JavaScript (el público usa celulares y Safari antiguos): sin `?.`, `??`, `let/const` ni funciones flecha.
- Nunca borres ni cambies google8951fd7ede5c2797.html (verificación de Google Search Console).
- No cambies el diseño general (`css/estilo.css`, cabecera, pie) salvo para corregir errores.

## Cola
- [x] Feriados 2027
- [x] Guía de vacaciones, playas, parques, rutas y malls chinos
- [ ] Calendario Fórmula 1 2027 (hora de Chile)
- [ ] Receta: marraqueta chilena paso a paso
- [ ] Receta: cheesecake (sin horno y al horno)
- [ ] Calendario UEFA Champions League 2026-27 (fase final, hora de Chile)
- [ ] Receta: pan de jamón venezolano
- [ ] Becas y gratuidad 2027: cómo postular con el FUAS
- [ ] Receta: kuchen de frambuesa del sur
- [ ] PAES y admisión 2027: fechas clave (DEMRE)
- [ ] Receta: hallulla casera
- [ ] Universidades acreditadas en Chile: públicas (estatales) y privadas, según la CNA
- [ ] Calendario Copa Libertadores 2027 (equipos chilenos)
- [ ] Carreras con mejor empleabilidad en Chile (mifuturo.cl)
- [ ] Tenis 2027: Grand Slams con fechas y hora de Chile
- [ ] Calendario escolar 2027 (MINEDUC): vacaciones de invierno por región
- [ ] Receta: pan dulce / pan de Pascua
- [ ] Fines de semana largos 2027: ideas de escapadas cerca de Santiago
- [ ] Puerto Montt y Puerto Varas: qué hacer en verano
- [ ] NBA y NFL 2027: fechas clave (Finales, Super Bowl) con hora de Chile
