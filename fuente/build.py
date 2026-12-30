# Genera ../index.html con todo incluido. Uso: python3 build.py (requiere Pillow)
import base64,os,re,urllib.parse
from PIL import Image
os.chdir(os.path.dirname(os.path.abspath(__file__)))
amber='#e9a43b'
def uri(f): return 'data:image/%s;base64,'%('png' if f.endswith('png') else 'jpeg')+base64.b64encode(open(f,'rb').read()).decode()
ENV='\n\nDelivery\nDirección: '
def wa(t): return 'https://wa.me/56956049212?text='+urllib.parse.quote(t)
PED=wa('Hola Fuente Küllay, quiero hacer un pedido')
def art(n,p,d=''): return f'<article><b>{n}</b><span>{p}</span>'+(f'<p>{d}</p>' if d else '')+'</article>'
def multi(n,d,ps): return f'<article class="m"><div><b>{n}</b>'+(f'<p>{d}</p>' if d else '')+'</div><dl>'+''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in ps)+'</dl></article>'
def sec(i,t,img,body): return f'\n<section id="{i}"><div class="tit"><h2>{t}</h2><img src="{uri(img)}" alt=""></div>\n{body}</section>'
F=[('Italiana','Tomate, palta y mayonesa','3.390 4.950 9.900'),('Chacarero','Poroto verde, tomate, ají verde y mayonesa','3.390 4.950 9.900'),('Brasileño','Palta y queso','3.390 4.950 9.900'),('Luco','Queso mozzarella','3.390 4.950 9.900'),('Luco champiñón','Queso mozzarella y champiñón','3.390 5.550 10.900'),('Completo','Chucrut, tomate y mayonesa','3.390 4.950 9.900'),('A lo pobre','Papas hilo, cebolla caramelizada, huevo frito y ciboulette','3.390 5.550 10.900'),('Gringo','Cebolla caramelizada, huevo frito y ciboulette','3.990 5.550 10.900'),('Küllay','Tomate, palta, mayonesa, queso y champiñón','4.590 5.900 11.500')]
fuente='<div class="list">'+'\n'.join(multi(n,d,zip(['Vienesa','Ass','Churrasco'],['$'+x for x in p.split()])) for n,d,p in F)+'</div><p class="nota"><b>Opción vegetariana.</b> Elige champiñones u otro vegetal para tu pedido.</p>'
papas='<div class="list">'+'\n'.join([art('Papas fritas chica','$2.900','400 gr'),art('Papas fritas mediana','$5.900','700 gr'),art('Papas fritas grande','$8.900','1.000 gr'),art('Salchipapas','$6.900'),'<h3>Para acompañar</h3>',art('Tutitos de pollo frito','$5.500','5 unidades'),art('Nuggets 6 / 12','$1.900 / $3.500'),art('Empanadas de queso','$1.200','3 unidades')])+'</div>'
def tf(n,t,f,d=''): return multi(n,d,[(a,'$'+v) for a,v in (('Tradicional',t),('Frío',f)) if v])
cafe='<div class="list"><h3>Café de especialidad</h3>'+'\n'.join([tf('Espresso','1.900',0),tf('Capuccino','2.900',0),tf('Americano','2.500',0),tf('Latte','3.300','3.900'),tf('Moccacino','3.500','3.900'),tf('Espresso naranja',0,'4.900'),tf('Café helado',0,'4.900','Espresso con leche y helado'),art('Syrup','$300','Consulta por sabores disponibles'),'<h3>Otros gustitos</h3>',tf('Chai latte','3.800','4.200'),tf('Matcha latte','4.200','5.300'),tf('Chocolate','3.500','3.900')])+'</div>'
beb='<div class="list"><h3>Más opciones</h3>'+'\n'.join([art('Té de hojas','$2.900','2 tazas en tetera'),art('Té','$1.000'),art('Smoothie','$3.900'),art('Jugo natural','$3.500'),art('Limonada menta jengibre','$3.500'),art('Limonada menta frambuesa','$3.800'),'<h3>Refrescos</h3>',art('Bebida en lata','$1.500'),art('Bebida 1,5 lts','$2.700'),art('Bebida 3 lts','$3.700'),art('Cerveza sin alcohol','$3.900'),art('Jugo néctar 1,5 lts','$2.500'),art('Agua mineral 500 cc','$1.000')])+'</div>'
P=[('Promo uno','8.990','2 vienesas a elección + papas fritas'),('Promo dos','11.900','3 vienesas a elección + papas fritas'),('Promo tres','11.900','2 ass a elección + papas fritas'),('Promo cuatro','15.900','3 ass a elección + papas fritas'),('Promo cinco','20.900','2 churrascos a elección + 2 cafés americanos o bebidas en lata')]
promos='\n'.join(f'<li><h3>{n}</h3><strong>${p}</strong><p>{d}</p><a href="{wa(f"Hola Fuente Küllay, quiero pedir la {n.lower()}: {d} (${p})"+ENV)}" target="_blank" rel="noopener" aria-label="Pedir {n.lower()} por WhatsApp">Pedir esta promo</a></li>' for n,p,d in P)
slides=''.join(f'<i{" class=ver" if n==1 else ""} style="background-image:url({uri(f"foto{n}.jpg")});background-position:{p}"></i>' for n,p in enumerate(['50% 55%','50% 22%','50% 65%','50% 52%','50% 60%'],1))
css=open('style.css').read().replace('AMBER',amber).replace('PATRON',uri('patron.png'))
html=f'''<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Carta Fuente Küllay</title>
<meta name="claude:search" content="Carta digital de Fuente Küllay en Graneros con vienesas, ass, churrascos, papas fritas, café de especialidad y bebidas, con precios. Muestra las promociones, botones para pedir por WhatsApp y un mapa. Fondo crema, dibujos a tinta y un encabezado con fotos del local que van cambiando detrás del logo.">
<link href="https://fonts.googleapis.com/css2?family=Berkshire+Swash&family=DM+Sans:wght@400;500;700&display=swap" rel="stylesheet">
<style>
{css}</style></head><body>
<div id="carga" role="status" aria-label="Cargando la carta"><img alt=""><i></i></div>
<header><div class="slides" aria-hidden="true">{slides}</div><h1><img class="logo" src="{uri('logo.png')}" width="840" height="840" alt="Fuente Küllay, desde 2026"></h1><a class="ig" href="https://www.instagram.com/fuentekullay" target="_blank" rel="noopener" aria-label="Instagram de Fuente Küllay"><svg viewBox="0 0 24 24" width="28" height="28" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5.2"/><circle cx="12" cy="12" r="4.2"/><circle cx="17.2" cy="6.8" r="1.3" fill="currentColor" stroke="none"/></svg></a></header>
<script>document.querySelector("#carga img").src=document.querySelector(".logo").src</script>
<nav aria-label="Categorías"><div class="cinta"><div class="grupo"><a href="#promos">Promociones</a><a href="#fuente">De la fuente</a><a href="#papas">Papas fritas</a><a href="#cafe">Café</a><a href="#bebidas">Para tomar</a><a href="#ubicacion">Ubicación</a></div></div></nav>
<section id="promos"><div class="in"><h2>Promociones</h2><p>Elige tu favorito y pídelo en promoción.</p><ul>
{promos}
</ul><p class="modo">Consumo en el local, retiro y delivery</p></div></section>
<main>{sec('fuente','De la fuente','completo.png',fuente)}{sec('papas','Papas fritas','papas.png',papas)}{sec('cafe','Café','taza.png',cafe)}{sec('bebidas','Para tomar','vaso.png',beb)}
<section id="ubicacion"><h2>Dónde estamos</h2><p>Camino Real con Av. La Compañía, Graneros, O’Higgins</p>
<div id="mapa"><a href="https://maps.app.goo.gl/BMKwZiaWe4923oKH7" target="_blank" rel="noopener"><picture><source media="(min-width:700px)" srcset="{uri('mapa.jpg')}"><img src="{uri('mapa-m.jpg')}" width="680" height="640" alt="Mapa: Fuente Küllay en Camino Real con Av. La Compañía, Graneros"></picture></a><small>Mapa © 2026 Google. Toca para abrirlo.</small></div>
<a class="btn" href="https://www.google.com/maps/dir/?api=1&amp;destination=-34.0666417,-70.7313387" target="_blank" rel="noopener">Cómo llegar</a></section></main>
<footer><h2>Pide tu delivery</h2><p>Escríbenos o llámanos al <a href="tel:+56956049212">+56 9 5604 9212</a></p><a class="btn" href="{PED}" target="_blank" rel="noopener">Pedir por WhatsApp</a></footer>
<a class="btn float" href="{PED}" target="_blank" rel="noopener" aria-label="Pedir por WhatsApp"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413Z"/></svg><span>WhatsApp</span></a>
<script>
// Fotos del encabezado: cambia cada 4 segundos
{{const f=[...document.querySelectorAll('.slides i')];let n=0;
setInterval(()=>{{f[n].classList.remove('ver');n=(n+1)%f.length;f[n].classList.add('ver')}},4000)}}
// Menú en carrusel (teléfono): avanza lento hacia la derecha, en bucle. Se puede arrastrar y tocar.
{{const nav=document.querySelector('nav'),cinta=nav.querySelector('.cinta'),g=cinta.firstElementChild;
const VEL=26,movil=matchMedia('(max-width:699px)'); // VEL: píxeles por segundo
for(let i=0;i<2;i++){{const c=g.cloneNode(true);c.classList.add('copia');c.setAttribute('aria-hidden','true');c.querySelectorAll('a').forEach(a=>a.tabIndex=-1);cinta.append(c)}}
let x=0,t0=0,pausa=0,arr=null,movio=false,foco=false;
const pinta=()=>{{const w=g.offsetWidth;x=((x%w)+w)%w;cinta.style.transform=movil.matches?`translate3d(${{x-w}}px,0,0)`:''}};
const paso=t=>{{const d=Math.min(t-t0,100)/1000;t0=t;if(movil.matches&&!arr&&!foco&&t>pausa){{x+=VEL*d;pinta()}}requestAnimationFrame(paso)}};
movil.addEventListener('change',pinta);pinta();requestAnimationFrame(paso);
nav.addEventListener('pointerdown',e=>{{if(movil.matches){{arr={{p:e.clientX,x}};movio=false}}}});
addEventListener('pointermove',e=>{{if(arr){{const d=e.clientX-arr.p;if(Math.abs(d)>6)movio=true;if(movio){{x=arr.x+d;pinta();const w=g.offsetWidth;if(Math.abs(d)>w/2){{arr={{p:e.clientX,x}}}}}}}}}});
const suelta=()=>{{if(arr){{arr=null;pausa=performance.now()+1500}}}};
addEventListener('pointerup',suelta);addEventListener('pointercancel',suelta);
nav.addEventListener('click',e=>{{if(movio){{e.preventDefault();movio=false}}}},true);
nav.addEventListener('dragstart',e=>e.preventDefault());
nav.addEventListener('focusin',e=>{{if(movil.matches&&e.target.matches(':focus-visible')){{foco=true;x=g.offsetWidth-e.target.offsetLeft+16;pinta();nav.scrollLeft=0}}}});
nav.addEventListener('focusout',()=>foco=false)}}
// En tu propio dominio (por ejemplo GitHub Pages) el mapa pasa a ser el de Google Maps interactivo.
// En la vista previa de Claude no se permiten mapas incrustados: ahí queda la imagen.
if(/^https?:$/.test(location.protocol)&&!/claude/.test(location.hostname)){{
  const f=document.createElement('iframe');
  f.src='https://maps.google.com/maps?q=-34.0666417,-70.7313387&z=17&hl=es&output=embed';
  f.title='Mapa de Fuente Küllay';f.loading='lazy';
  document.getElementById('mapa').replaceChildren(f);
}}
</script>
</body></html>'''
open('../index.html','w').write(html); print(amber,len(html))
