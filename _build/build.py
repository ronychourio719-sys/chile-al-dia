# -*- coding: utf-8 -*-
"""Generador del sitio Chile al Día.
Uso: python3 _build/build.py   (desde la carpeta del repositorio)
Cada página vive en _build/paginas/*.html con una cabecera de metadatos:
<!--
titulo: ...
descripcion: ...
seccion: vacaciones | calendarios | recetas | datos | sitio
icono: 🏖️
resumen: texto corto para la tarjeta de la portada
actualizado: 2027-01-01
-->
"""
import os, re, glob, datetime, html

BASE = "https://ronychourio719-sys.github.io/chile-al-dia/"
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MESES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto",
         "septiembre", "octubre", "noviembre", "diciembre"]

SECCIONES = [
    ("vacaciones", "🏖️ Vacaciones en Chile", "Playas, parques, rutas y panoramas para el verano."),
    ("calendarios", "📅 Calendarios", "Feriados, fines de semana largos y deportes."),
    ("recetas", "🧁 Recetas", "Panadería y pastelería paso a paso."),
    ("educacion", "🎓 Educación", "Carreras, universidades, becas y admisión."),
    ("datos", "📊 Chile en datos", "Clima, economía y trámites, con fuentes oficiales."),
]

PROXIMAMENTE = {
    "calendarios": [("⚽", "Calendario de fútbol 2027", "Champions, Libertadores y Liga de Primera."),
                    ("🏎️", "Fórmula 1 2027", "Todas las carreras con hora de Chile."),
                    ("🎾", "Tenis y NBA 2027", "Grand Slams y fechas clave.")],
    "recetas": [("🍰", "Cheesecake", "Paso a paso, sin horno y al horno."),
                ("🥖", "Marraqueta y hallulla", "El pan chileno de todos los días."),
                ("🫓", "Pan de jamón venezolano", "La receta clásica."),
                ("🥧", "Kuchen del sur", "De frambuesa y de manzana.")],
    "educacion": [("🎓", "Carreras más buscadas", "Con empleabilidad y sueldos de mifuturo.cl."),
                  ("🏫", "Universidades públicas y privadas", "Acreditación según la CNA."),
                  ("💰", "Becas y gratuidad", "Cómo postular con el FUAS, paso a paso."),
                  ("📝", "PAES y admisión 2027", "Fechas y puntajes, según el DEMRE.")],
    "datos": [("🌡️", "Calor y temperaturas", "Por ciudad, con datos de la DMC."),
              ("💵", "Cobre, dólar y bencina", "Con datos del Banco Central y la CNE."),
              ("🏛️", "Trámites del Estado", "Guías hacia ChileAtiende.")],
}

CABEZA = """<!DOCTYPE html>
<html lang="es-CL">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titulo_full}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Chile al Día">
<meta property="og:title" content="{titulo}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:locale" content="es_CL">
<meta name="twitter:card" content="summary">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'%3E%3Ctext y='.9em' font-size='90'%3E%F0%9F%87%A8%F0%9F%87%B1%3C/text%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Nunito+Sans:wght@400;600;700;800;900&display=swap">
<link rel="stylesheet" href="css/estilo.css">
<!-- Google AdSense: cuando te aprueben, pega aquí el código que te da Google -->
{jsonld}
</head>
<body>
<header class="top"><div class="wrap">
<a class="logo" href="index.html"><span style="font-size:26px">🇨🇱</span><span>Chile <b>al Día</b></span></a>
<nav class="menu" aria-label="Principal"><a href="vacaciones-en-chile.html">Vacaciones</a><a href="feriados-chile-2027.html">Feriados 2027</a><a href="index.html#calendarios">Calendarios</a><a href="sobre.html">Quiénes somos</a></nav>
</div></header>
"""

PIE = """<footer class="foot"><div class="wrap"><div class="row">
<div><b style="color:#fff;font-size:16px">🇨🇱 Chile al Día</b><br>Información útil para Chile, hecha en Puerto Montt.<br>Revisamos cada dato con fuentes oficiales y lo citamos.</div>
<div><a href="index.html">Inicio</a> · <a href="sobre.html">Quiénes somos</a> · <a href="privacidad.html">Privacidad</a> · <a href="contacto.html">Contacto</a></div>
</div><p style="margin-top:18px;opacity:.75">La información es referencial. Horarios, precios y fechas pueden cambiar: confírmalos siempre en la fuente oficial antes de viajar o hacer un trámite.</p></div></footer>
</body>
</html>
"""


def fecha_larga(iso):
    d = datetime.date.fromisoformat(iso)
    return "%d de %s de %d" % (d.day, MESES[d.month - 1], d.year)


def leer(fn):
    txt = open(fn, encoding="utf-8").read()
    m = re.match(r"\s*<!--(.*?)-->\s*", txt, re.S)
    meta = {}
    for linea in m.group(1).strip().splitlines():
        k, _, v = linea.partition(":")
        meta[k.strip()] = v.strip()
    meta["cuerpo"] = txt[m.end():]
    meta["archivo"] = os.path.basename(fn)
    return meta


def jsonld(p, url):
    tit = html.escape(p["titulo"], quote=True).replace("&#x27;", "'")
    return ('<script type="application/ld+json">{"@context":"https://schema.org","@type":"Article",'
            '"headline":"%s","dateModified":"%s","inLanguage":"es-CL",'
            '"author":{"@type":"Organization","name":"Chile al Día"},'
            '"publisher":{"@type":"Organization","name":"Chile al Día"},"mainEntityOfPage":"%s"}</script>'
            % (tit.replace('"', '\\"'), p.get("actualizado", ""), url))


def pagina(p):
    url = BASE + ("" if p["archivo"] == "index.html" else p["archivo"])
    titulo_full = p["titulo"] if p["archivo"] == "index.html" else p["titulo"] + " | Chile al Día"
    cuerpo = p["cuerpo"]
    if p.get("actualizado") and p.get("seccion") not in ("sitio", "portada"):
        cuerpo = cuerpo.replace("{{ACTUALIZADO}}", fecha_larga(p["actualizado"]))
    out = CABEZA.format(titulo_full=html.escape(titulo_full), titulo=html.escape(p["titulo"]),
                        desc=html.escape(p["descripcion"]), url=url,
                        jsonld=jsonld(p, url) if p.get("seccion") not in ("sitio", "portada") else "")
    return out + cuerpo + PIE


def portada(paginas):
    bloques = []
    for sec, nombre, sub in SECCIONES:
        tarjetas = []
        for p in sorted([q for q in paginas if q.get("seccion") == sec], key=lambda q: q.get("orden", "50")):
            tarjetas.append('<a class="card" href="%s"><div class="ico">%s</div><h3>%s</h3><p>%s</p></a>'
                            % (p["archivo"], p.get("icono", "📄"), html.escape(p.get("corto", p["titulo"])),
                               html.escape(p.get("resumen", ""))))
        for ico, t, r in PROXIMAMENTE.get(sec, []):
            tarjetas.append('<div class="card soon"><div class="ico">%s</div><h3>%s</h3><p>%s</p><span class="pill">Muy pronto</span></div>' % (ico, t, r))
        if tarjetas:
            bloques.append('<section class="band" id="%s"><div class="wrap"><h2 class="sec">%s</h2><p class="sub">%s</p><div class="grid">%s</div></div></section>'
                           % (sec, nombre, sub, "".join(tarjetas)))
    return "\n".join(bloques)


def main():
    paginas = [leer(f) for f in sorted(glob.glob(os.path.join(RAIZ, "_build", "paginas", "*.html")))]
    for p in paginas:
        if p["archivo"] == "index.html":
            p["cuerpo"] = p["cuerpo"].replace("{{SECCIONES}}", portada(paginas))
        open(os.path.join(RAIZ, p["archivo"]), "w", encoding="utf-8").write(pagina(p))
    hoy = datetime.date.today().isoformat()
    urls = []
    for p in paginas:
        loc = BASE + ("" if p["archivo"] == "index.html" else p["archivo"])
        urls.append("<url><loc>%s</loc><lastmod>%s</lastmod></url>" % (loc, p.get("actualizado", hoy)))
    open(os.path.join(RAIZ, "sitemap.xml"), "w", encoding="utf-8").write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "\n".join(urls) + "\n</urlset>\n")
    open(os.path.join(RAIZ, "robots.txt"), "w", encoding="utf-8").write(
        "User-agent: *\nAllow: /\n\nSitemap: %ssitemap.xml\n" % BASE)
    print("Páginas generadas:", len(paginas))


if __name__ == "__main__":
    main()
