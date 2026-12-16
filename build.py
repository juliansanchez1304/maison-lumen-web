import os
P='public'
FORM='https://formspree.io/f/xdezdero'
EMAIL='maisonlumenofficial@gmail.com'
M={
'dani':dict(n='Dani',age=29,tag='Deportivo · Lifestyle · Automoción',
 short='Cercano, atlético y seguro de sí mismo.',
 bio='Dani es el rostro masculino de Maison Lumen: un perfil deportivo y natural, con una sonrisa cercana que funciona igual de bien en una calle de ciudad que junto a un coche. Ya ha sido presentador de un vídeo real de producto.',
 uses=['Movilidad y automoción','Ropa casual y deportiva','Tecnología y gadgets','Presentaciones y reseñas en vídeo']),
'lucia':dict(n='Lucía',age=24,tag='Moda urbana · Streetwear · Belleza',
 short='Fresca, espontánea y muy de calle.',
 bio='Lucía representa la moda urbana contemporánea: tonos neutros, siluetas amplias y una naturalidad que conecta con un público joven. Pensada para tiendas online de moda, accesorios y estilo de vida.',
 uses=['Moda urbana y casual','Accesorios y calzado','Cosmética y cuidado personal','Contenido para redes sociales']),
'marta':dict(n='Marta',age=47,tag='Elegancia · Madurez · Estilo clásico',
 short='Serena, elegante y con mucha presencia.',
 bio='Marta aporta sofisticación y confianza. Es la cara ideal para marcas que se dirigen a un público adulto y buscan una imagen cuidada, clásica y cercana, lejos de los estereotipos de edad.',
 uses=['Moda y vestir clásico','Joyería y complementos','Hogar, decoración y bienestar','Servicios y marcas premium']),
}
PORT={'dani': [('tecnologia', 'Tecnología', 'Dani con un portátil y auriculares, modelo virtual generado con IA'), ('deporte', 'Ropa deportiva', 'Dani con ropa deportiva en un parque, modelo virtual generado con IA'), ('verano', 'Verano', 'Dani en un paseo marítimo al atardecer, modelo virtual generado con IA'), ('campana', 'Campaña premium', 'Dani en una campaña editorial con abrigo, modelo virtual generado con IA')], 'lucia': [('accesorios', 'Accesorios', 'Lucía con un bolso en la calle, modelo virtual generada con IA'), ('cosmetica', 'Cosmética', 'Lucía con un tarro de cosmética, modelo virtual generada con IA'), ('calzado', 'Calzado', 'Lucía con zapatillas blancas, modelo virtual generada con IA'), ('verano', 'Verano', 'Lucía en la playa al atardecer con look de verano, modelo virtual generada con IA')], 'marta': [('joyeria', 'Joyería', 'Marta con collar y pendientes de oro, modelo virtual generada con IA'), ('hogar', 'Hogar y decoración', 'Marta en un salón elegante, modelo virtual generada con IA'), ('campana', 'Campaña premium', 'Marta en una campaña editorial con abrigo, modelo virtual generada con IA'), ('verano', 'Verano', 'Marta en una terraza mediterránea al atardecer, modelo virtual generada con IA')]}
def pf(k):
    return '<section class="sec"><h2>Portfolio</h2><p class="sub">Un mismo rostro en distintos sectores.</p><div class="grid four">'+''.join(f'<figure class="pi"><img src="img/{k}-p-{n}.jpg" alt="{a}" loading="lazy"><span class="ia">Generado con IA</span><figcaption>{t}</figcaption></figure>' for n,t,a in PORT[k])+'</div></section>'
def page(fn,title,desc,body,og='img/og.jpg',depth=0,cls=''):
    nav=[('index.html','Inicio'),('modelos.html','Modelos'),('servicios.html','Servicios'),('contacto.html','Contacto')]
    nv=''.join(f'<a href="{h}"{" class=on" if h==fn else ""}>{t}</a>' for h,t in nav)
    html=f'''<!doctype html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:type" content="website"><meta property="og:image" content="{og}">
<meta name="robots" content="index,follow"><meta name="google-site-verification" content="k5zcCrfzplZQhk1rgxSubU53p3hj3R9Tj0brAPf6EVA"><link rel="icon" href="favicon.ico" sizes="any"><link rel="icon" type="image/png" sizes="32x32" href="favicon-32.png"><link rel="apple-touch-icon" href="apple-touch-icon.png"><link rel="stylesheet" href="style.css"></head>
<body class="{cls}"><header class="top"><a class="logo" href="index.html">Maison <em>Lumen</em></a><nav>{nv}</nav></header>
<main>{body}</main>
<footer><div class="fwrap"><div><strong class="logo">Maison <em>Lumen</em></strong><p>Agencia de modelos virtuales creados con inteligencia artificial.</p></div>
<div><a href="modelos.html">Modelos</a><a href="servicios.html">Servicios</a><a href="contacto.html">Contacto</a></div>
<div><a href="transparencia-ia.html">Transparencia IA</a><a href="aviso-legal.html">Aviso legal</a><a href="privacidad.html">Privacidad</a><a href="cookies.html">Cookies</a><a href="#" onclick="mlCookies();return false">Configurar cookies</a></div></div>
<p class="fine">Todas las personas que aparecen en este sitio son personajes ficticios generados con IA. No existen personas reales detrás de ellas. © 2026 Maison Lumen.</p></footer><div id="ck" class="ck" hidden><p>Usamos cookies analíticas de Google Analytics para medir las visitas, solo si las aceptas. Más información en la <a href="cookies.html">política de cookies</a>.</p><div><button id="ck-n" class="btn ghost">Rechazar</button><button id="ck-y" class="btn">Aceptar</button></div></div>
<script>(function(){{var K="ml_ck",b=document.getElementById("ck");function load(){{window.dataLayer=window.dataLayer||[];function g(){{dataLayer.push(arguments)}}g("js",new Date());var s=document.createElement("script");s.async=1;s.src="https://www.googletagmanager.com/gtm.js?id=GTM-K5T8RJ7X";document.head.appendChild(s)}}var v=null;try{{v=localStorage.getItem(K)}}catch(e){{}}if(v==="1"){{load()}}else if(v===null){{b.hidden=false}}document.getElementById("ck-y").onclick=function(){{try{{localStorage.setItem(K,"1")}}catch(e){{}}b.hidden=true;load()}};document.getElementById("ck-n").onclick=function(){{try{{localStorage.setItem(K,"0")}}catch(e){{}}b.hidden=true}};window.mlCookies=function(){{try{{localStorage.removeItem(K)}}catch(e){{}}b.hidden=false}}}})()</script></body></html>'''
    open(f'{P}/{fn}','w',encoding='utf-8').write(html)
def card(k):
    m=M[k]
    return f'<a class="card" href="{k}.html"><img src="img/{k}-retrato.jpg" alt="{m["n"]}, modelo virtual de Maison Lumen, generada con IA" loading="lazy"><span class="ia">Generado con IA</span><div class="cap"><h3>{m["n"]}, {m["age"]}</h3><p>{m["tag"]}</p></div></a>'
# index
page('index.html','Maison Lumen · Agencia de modelos virtuales con IA','Modelos virtuales con rostro propio para tiendas online y marcas: fotos, vídeo y licencias de personaje. Transparentes y etiquetados como contenido generado con IA.',
f'''<section class="hero"><div class="hero-t"><p class="eyebrow">Agencia de modelos virtuales</p><h1>Rostros con identidad propia, <em>listos para tu marca</em></h1>
<p class="lead">Creamos modelos virtuales coherentes y reconocibles para tiendas online y marcas que quieren imagen profesional y constante, sin sesiones físicas.</p>
<p><a class="btn" href="contacto.html">Solicitar un piloto gratuito</a> <a class="btn ghost" href="modelos.html">Ver modelos</a></p></div>
<div class="hero-i"><img src="img/lucia-lifestyle.jpg" alt="Lucía paseando por una calle urbana, modelo virtual generada con IA"><span class="ia">Generado con IA</span></div></section>
<section class="sec"><h2>Nuestros modelos</h2><p class="sub">Tres personajes base, con su propio estilo, edad y universo de marca.</p><div class="grid">{card('dani')}{card('lucia')}{card('marta')}</div></section>
<section class="sec alt"><h2>Por qué un modelo virtual</h2><div class="cols">
<div><h3>Coherencia</h3><p>La misma cara y el mismo estilo en cada foto y vídeo, campaña tras campaña.</p></div>
<div><h3>Agilidad</h3><p>Contenido nuevo sin estudio, desplazamientos ni agendas que coordinar.</p></div>
<div><h3>Transparencia</h3><p>Todo el contenido se etiqueta como generado con IA, conforme a la normativa europea.</p></div></div></section>
<section class="sec cta"><h2>¿Probamos con tu marca?</h2><p>Estamos en fase de lanzamiento y ofrecemos pilotos gratuitos a un número limitado de proyectos.</p><p><a class="btn" href="contacto.html">Quiero un piloto</a></p></section>''')
# modelos
page('modelos.html','Modelos · Maison Lumen','Conoce a Dani, Lucía y Marta: tres modelos virtuales generados con IA para moda, automoción y estilo de vida.',
f'''<section class="sec"><h1>Modelos</h1><p class="sub">Personajes virtuales, todos generados con inteligencia artificial.</p><div class="grid">{card('dani')}{card('lucia')}{card('marta')}</div></section>''')
# fichas
for k,m in M.items():
    others=[o for o in M if o!=k]
    page(f'{k}.html',f'{m["n"]} · Modelo virtual · Maison Lumen',f'{m["n"]}, {m["age"]} años. {m["tag"]}. Modelo virtual generada con IA de Maison Lumen.',
    f'''<section class="sec prof"><div class="prof-t"><p class="eyebrow">{m["tag"]}</p><h1>{m["n"]}, {m["age"]}</h1><p class="lead">{m["short"]}</p><p>{m["bio"]}</p>
<h3>Ideal para</h3><ul>{''.join(f"<li>{u}</li>" for u in m["uses"])}</ul>
<p class="note">Personaje ficticio generado con inteligencia artificial.</p>
<p><a class="btn" href="contacto.html?modelo={m["n"]}">Pedir un piloto con {m["n"]}</a></p></div>
<div class="gal"><figure><img src="img/{k}-retrato.jpg" alt="Retrato de {m["n"]}, modelo virtual generada con IA"><span class="ia">Generado con IA</span></figure>
<figure><img src="img/{k}-cuerpo.jpg" alt="{m["n"]} de cuerpo entero, modelo virtual generada con IA" loading="lazy"><span class="ia">Generado con IA</span></figure>
<figure><img src="img/{k}-perfil.jpg" alt="{m["n"]} en plano de tres cuartos, modelo virtual generada con IA" loading="lazy"><span class="ia">Generado con IA</span></figure>
<figure><img src="img/{k}-lifestyle.jpg" alt="{m["n"]} en una escena lifestyle, modelo virtual generada con IA" loading="lazy"><span class="ia">Generado con IA</span></figure></div></section>
'''+pf(k)+f'''<section class="sec alt"><h2>Otros modelos</h2><div class="grid two">{card(others[0])}{card(others[1])}</div></section>''',og=f'img/{k}-retrato.jpg')
# servicios
page('servicios.html','Servicios · Maison Lumen','Sesiones de fotos y vídeo con modelos virtuales, licencias de personaje y bancos de imágenes para tiendas online y marcas.',
'''<section class="sec"><h1>Servicios</h1><p class="sub">Estamos en fase de lanzamiento: estas son nuestras tarifas orientativas y se confirman con cada proyecto.</p><div class="cols c2">
<div><h3>Sesiones de fotos</h3><p>Imágenes de producto y de estilo de vida con el modelo que elijas, adaptadas a tu marca y a tu catálogo.</p></div>
<div><h3>Vídeo corto</h3><p>Vídeos verticales para redes sociales: presentaciones, reseñas y anuncios con el mismo rostro de siempre.</p></div>
<div><h3>Licencia de personaje</h3><p>Uso continuado de un modelo para tu marca durante un periodo acordado, con condiciones claras de uso.</p></div>
<div><h3>Suscripción de contenido</h3><p>Entrega periódica de contenido nuevo para mantener tu tienda y tus redes siempre actualizadas.</p></div></div>
<h2>Tarifas orientativas</h2><div class="prices">
<div class="price free"><h3>Piloto gratuito</h3><p class="amt">0 €</p><p>3 fotos y 1 vídeo corto para que veas el resultado con tu marca. Plazas limitadas.</p></div>
<div class="price"><h3>Pack 10 fotos</h3><p class="amt">99 €</p><p>Imágenes de producto o de estilo de vida con el modelo que elijas.</p></div>
<div class="price"><h3>Pack 30 fotos</h3><p class="amt">249 €</p><p>Catálogo completo con varios looks y escenas. Menor precio por imagen.</p></div>
<div class="price"><h3>Vídeo corto vertical</h3><p class="amt">desde 49 €</p><p>Hasta 79 € según duración y complejidad. Pensado para redes sociales.</p></div>
<div class="price"><h3>Licencia mensual</h3><p class="amt">149 – 299 € / mes</p><p>Uso continuado de un modelo para tu marca, según el alcance acordado.</p></div></div>
<p class="note">Precios orientativos en euros, sujetos a confirmación según el proyecto. Escríbenos y te preparamos un presupuesto sin compromiso.</p>
<h2>Cómo trabajamos</h2><ol class="steps"><li><strong>Nos cuentas tu marca</strong> y el tipo de contenido que necesitas.</li><li><strong>Elegimos el modelo</strong> que mejor encaja con tu público.</li><li><strong>Producimos un piloto gratuito</strong> para que veas el resultado.</li><li><strong>Acordamos</strong> cómo seguir, si te encaja.</li></ol>
<p class="note">Todo el contenido se entrega con indicación clara de que ha sido generado con IA, conforme al artículo 50 del Reglamento (UE) 2024/1689.</p>
<p><a class="btn" href="contacto.html">Solicitar un piloto gratuito</a></p></section>''')
# contacto
page('contacto.html','Contacto · Maison Lumen','Solicita un piloto gratuito con un modelo virtual de Maison Lumen.',
f'''<section class="sec narrow"><h1>Contacto</h1><p class="sub">Cuéntanos qué necesitas y te respondemos por correo.</p>
<form action="{FORM}" method="POST" class="form"><label>Nombre<input name="nombre" required></label><label>Correo electrónico<input type="email" name="email" required></label>
<label>Empresa o tienda<input name="empresa"></label>
<label>Modelo de interés<select name="modelo"><option>Aún no lo sé</option><option>Dani</option><option>Lucía</option><option>Marta</option></select></label>
<label>Mensaje<textarea name="mensaje" rows="5" required></textarea></label>
<label class="chk"><input type="checkbox" name="privacidad" required> He leído y acepto la <a href="privacidad.html">política de privacidad</a>.</label>
<input type="text" name="_gotcha" style="display:none" tabindex="-1" autocomplete="off">
<button class="btn" type="submit">Enviar</button></form></section>
<script>var m=new URLSearchParams(location.search).get("modelo");if(m){{var s=document.querySelector("select[name=modelo]");for(var i=0;i<s.options.length;i++){{if(s.options[i].text==m)s.selectedIndex=i}}}}</script>''')
# transparencia
page('transparencia-ia.html','Transparencia sobre IA · Maison Lumen','Todas las imágenes y vídeos de Maison Lumen están generados con inteligencia artificial.',
'''<section class="sec narrow legal"><h1>Transparencia sobre IA</h1>
<p>Los modelos de Maison Lumen (Dani, Lucía y Marta) son personajes ficticios creados con herramientas de inteligencia artificial. No representan a ninguna persona real y cualquier parecido con una persona existente es casual.</p>
<p>Todas las imágenes y vídeos que publicamos o entregamos a clientes se identifican como contenido generado o manipulado artificialmente, de acuerdo con el artículo 50 del Reglamento (UE) 2024/1689 sobre inteligencia artificial.</p>
<p>Si utilizas nuestro contenido en tu tienda o en tus redes, te pedimos que mantengas esa indicación visible.</p></section>''')
# legales
OWN='<p><strong>Titular:</strong> Francisco Julián Sánchez León<br><strong>NIF:</strong> 28488555L<br><strong>Domicilio:</strong> Calle Almazara, 2, 41830 Huévar del Aljarafe (Sevilla)<br><strong>Correo:</strong> '+EMAIL+'</p>'
page('aviso-legal.html','Aviso legal · Maison Lumen','Aviso legal de Maison Lumen.',
f'''<section class="sec narrow legal"><h1>Aviso legal</h1><p>En cumplimiento de la Ley 34/2002 de servicios de la sociedad de la información y de comercio electrónico (LSSI-CE), se informa de los datos del titular de este sitio web.</p>{OWN}
<h3>Propiedad intelectual</h3><p>Los textos, imágenes y personajes virtuales de este sitio son propiedad del titular. Queda prohibida su reproducción o uso comercial sin autorización expresa.</p>
<h3>Responsabilidad</h3><p>El titular no se hace responsable de los daños derivados de un uso indebido del sitio ni de los contenidos de enlaces externos.</p>
<h3>Legislación aplicable</h3><p>Este aviso se rige por la legislación española.</p></section>''')
page('privacidad.html','Política de privacidad · Maison Lumen','Política de privacidad de Maison Lumen.',
f'''<section class="sec narrow legal"><h1>Política de privacidad</h1><h3>Responsable</h3>{OWN}
<h3>Finalidad</h3><p>Atender las solicitudes que envías por el formulario de contacto.</p>
<h3>Datos tratados</h3><p>Nombre, correo electrónico, empresa (opcional) y el mensaje que escribas.</p>
<h3>Base jurídica</h3><p>Tu consentimiento (art. 6.1.a RGPD) al enviar el formulario.</p>
<h3>Destinatarios</h3><p>Utilizamos Formspree como proveedor para recibir los mensajes del formulario, que puede tratar datos fuera del Espacio Económico Europeo con las garantías previstas por la normativa.</p>
<h3>Analítica web</h3><p>Si aceptas las cookies analíticas, Google Analytics (Google Ireland Limited) trata datos de navegación de forma agregada (páginas vistas, dispositivo, país aproximado) para medir el uso de la web. Base jurídica: tu consentimiento (art. 6.1.a RGPD), que puedes retirar en cualquier momento desde «Configurar cookies». Más detalles en la política de cookies.</p><h3>Conservación</h3><p>Conservaremos los datos mientras dure la conversación y, después, durante los plazos legales aplicables.</p>
<h3>Derechos</h3><p>Puedes ejercer tus derechos de acceso, rectificación, supresión, oposición, limitación y portabilidad escribiendo a '''+EMAIL+'''. También puedes reclamar ante la Agencia Española de Protección de Datos (aepd.es).</p></section>''')
page('cookies.html','Política de cookies · Maison Lumen','Política de cookies de Maison Lumen.',
'''<section class="sec narrow legal"><h1>Política de cookies</h1><p>Este sitio utiliza Google Analytics (Google Ireland Limited) para medir de forma agregada las visitas y mejorar la web. Solo se activa si pulsas «Aceptar» en el aviso de cookies; si pulsas «Rechazar» o no eliges, no se carga ni se instala ninguna cookie analítica.</p><h3>Cookies utilizadas</h3><p>Cookies analíticas de terceros de Google (por ejemplo _ga y _ga_*), con una duración de hasta 2 años, que sirven para distinguir visitantes y sesiones y obtener estadísticas de uso. Además, guardamos en tu navegador una preferencia técnica (ml_ck) con tu elección, para no volver a preguntarte.</p><h3>Cómo cambiar tu elección</h3><p>Puedes cambiarla en cualquier momento con el enlace «Configurar cookies» del pie de página, y eliminar las cookies desde los ajustes de tu navegador.</p><p>Google puede tratar datos fuera del Espacio Económico Europeo con las garantías previstas por la normativa. Más información en la política de privacidad de Google.</p></section>''')
BASE='https://maison-lumen-web.lumenmodels.workers.dev'
open(P+'/robots.txt','w').write('User-agent: *\nAllow: /\n\nSitemap: '+BASE+'/sitemap.xml\n')
_pg=['','modelos','dani','lucia','marta','servicios','contacto','transparencia-ia','aviso-legal','privacidad','cookies']
open(P+'/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{BASE}/{x}</loc></url>\n' for x in _pg)+'</urlset>\n')
