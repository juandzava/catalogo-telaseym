"""Genera la landing mayorista /por-mayor/ con los precios y largos de rollo de catalogo.json."""
import json, re, html
from pathlib import Path
import site_config as C
from build_pages import GA, ICONS, FONTS, bc_ld

ROOT = Path(__file__).resolve().parent.parent
SITE = 'https://telaseym.com'
PATH = '/por-mayor/'
TITLE = 'Telas por rollo en Gamarra para talleres y marcas | Telas E&M'
DESC = 'Cotiza telas importadas por rollo: licras, sastrería, linos, encajes y satines con precio publicado. Recojo en Gamarra, delivery en Lima y despacho a provincia.'
CATS = [('todas', 'Todas'), ('licras', 'Licras'), ('sastreria', 'Sastrería'), ('fluidas', 'Linos y fluidas'), ('encajes', 'Encajes y bordados'), ('fiesta', 'Fiesta')]
PORTADA = ['licra-americana', 'crepe-cey', 'satin-sara', 'lino-rayon', 'encaje-vipure', 'satin-sasha', 'nansu-rayas']
RUBROS = ['Taller de confección', 'Marca de ropa', 'Tienda de telas', 'Confección a medida', 'Otro']

e = lambda s: html.escape(str(s), quote=True)
soles = lambda n: f'S/{n:,}'


def rollo(f):
    """Largo mínimo y máximo del rollo en metros, o None si el catálogo no lo tiene."""
    n = [int(x) for x in re.findall(r'\d+', f.get('rollo', ''))]
    return (min(n), max(n)) if n else None


def fila(f):
    r = rollo(f)
    if r:
        lo, hi = r[0] * f['pr'], r[1] * f['pr']
        precio = soles(lo) if lo == hi else f'{soles(lo)} a {soles(hi)}'
        detalle = f"Rollo de {e(f['rollo'])}, a {soles(f['pr'])} el metro"
    else:
        precio, detalle = f"{soles(f['pr'])} el metro", 'Largo del rollo por confirmar'
    n = e(f['name'])
    return f'''<li class="tela" data-slug="{e(f['slug'])}" data-cat="{e(f['cat'])}">
<img src="/{e(f['hero'])}" alt="" width="88" height="110" loading="lazy">
<div class="d"><h3>{n}</h3><b>{precio}</b><span>{detalle}</span><a href="/telas/{e(f['slug'])}/" target="_blank" rel="noopener">Ver {len(f['colors'])} colores<span class="vh"> de {n}</span></a></div>
<div class="q"><button type="button" data-d="-1" aria-label="Quitar un rollo de {n}" disabled>−</button><output aria-label="Rollos de {n}">0</output><button type="button" data-d="1" aria-label="Agregar un rollo de {n}">+</button></div></li>'''


CSS = '''
:root{--navy:#2e3c5a;--green:#4f9b45;--cream:#fbf8f2;--white:#fff;--line:#dcd9d1;--muted:#59647b;color-scheme:light}
*{box-sizing:border-box;min-width:0}html{scroll-behavior:smooth}
body{margin:0;background:var(--cream);color:var(--navy);font:17px/1.5 Figtree,system-ui,sans-serif;overflow-x:clip}
img{display:block;max-width:100%}h1,h2,h3,p,ul,ol{margin:0;padding:0}ul,ol{list-style:none}a{color:inherit}button,input,select,textarea{font:inherit;color:inherit}
h1{font-size:clamp(36px,5.2vw,60px);line-height:1.04;font-weight:800;letter-spacing:-.025em;text-wrap:balance}
h2{font-size:clamp(28px,3.4vw,40px);line-height:1.1;font-weight:800;letter-spacing:-.02em;text-wrap:balance}
.w{max-width:1200px;margin-inline:auto;padding-inline:max(18px,3vw)}
.vh{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}
:focus-visible{outline:3px solid var(--green);outline-offset:3px}
.go{display:inline-flex;align-items:center;justify-content:center;min-height:56px;padding:12px 28px;border:0;border-radius:12px;background:var(--green);color:#fff;font-size:19px;font-weight:800;text-decoration:none;cursor:pointer}
.go:hover{background:#458b3c}
header{background:var(--white)}header .w{display:flex;align-items:center;justify-content:space-between;padding-block:12px}
header img{width:68px;height:auto}header nav{display:flex;gap:24px;font-weight:700}header nav a{padding-block:10px;text-underline-offset:5px}
.hero{background:var(--navy);color:#fff;display:grid}
.hero .t{padding:36px max(18px,3vw) 32px;display:grid;gap:18px;justify-items:start;align-content:center}
.hero p{font-size:19px;max-width:36ch;color:#e3e7ef}
.rollos{display:grid;grid-template-columns:repeat(7,1fr);gap:3px;height:190px;overflow:hidden}
.rollos img{width:100%;height:100%;object-fit:cover}
.rollos span{position:relative;overflow:hidden}.rollos span::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(20,28,48,.5),transparent 32%,rgba(255,255,255,.16) 50%,transparent 66%,rgba(20,28,48,.5))}
.datos{background:var(--white)}.datos ul{display:grid;gap:14px;padding-block:24px}.datos b{display:block;font-size:19px}.datos span{color:var(--muted)}
.cot{padding-block:48px 64px;display:grid;gap:36px}
.cot .intro{margin-top:10px;color:var(--muted);max-width:60ch}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin-block:20px 6px}
.chips button{min-height:44px;padding:8px 16px;border:1px solid var(--line);border-radius:12px;background:var(--white);font-weight:700;font-size:16px;cursor:pointer}
.chips [aria-pressed=true]{background:var(--navy);border-color:var(--navy);color:#fff}
.tela{display:grid;grid-template-columns:76px 1fr auto;gap:14px;align-items:center;padding-block:14px;border-bottom:1px solid var(--line)}
.tela[hidden]{display:none}.tela img{width:76px;height:95px;object-fit:cover;border-radius:8px}
.tela h3{font-size:18px;line-height:1.2}.tela .d{display:grid;gap:2px;font-size:15px;justify-items:start}.tela .d b{font-size:17px}.tela .d>span{color:var(--muted)}.tela a{font-weight:700;text-underline-offset:4px;padding-block:4px}
.q{display:grid;grid-template-columns:44px 30px 44px;align-items:center;text-align:center;font-weight:800;font-size:18px}
.q button{height:44px;border:1px solid var(--navy);border-radius:10px;background:var(--white);font-size:22px;line-height:1;cursor:pointer}.q button:disabled{border-color:var(--line);color:#9aa1b0;cursor:default}
.tela.on .q button:last-child{background:var(--navy);color:#fff}
#cotiza{background:var(--white);border-radius:16px;padding:24px 20px;align-self:start;scroll-margin-top:16px}
#cotiza h2{font-size:28px}
#lista{margin-block:14px;display:grid;gap:8px}#lista li{display:flex;justify-content:space-between;gap:16px}#lista b{white-space:nowrap}
#vacio{margin-block:12px;color:var(--muted)}
#total{border-top:2px solid var(--navy);padding-top:12px;margin-bottom:20px}#total b{display:block;font-size:28px;line-height:1.2}#total span{color:var(--muted);font-size:15px}
form{display:grid;gap:14px}label{display:grid;gap:5px;font-weight:700;font-size:16px}
input,select,textarea{width:100%;min-height:50px;border:1px solid #8b93a5;border-radius:10px;background:var(--white);padding:11px 13px;font-size:17px;font-weight:500}textarea{min-height:76px;resize:vertical}
.chk{display:flex;gap:10px;align-items:flex-start;font-weight:500}.chk input{width:22px;min-height:22px;height:22px;flex:none;margin:1px 0 0;accent-color:var(--green)}
.nota{font-size:14px;color:var(--muted)}#listo{background:var(--cream);border-radius:12px;padding:18px;display:grid;gap:12px}
[hidden]{display:none!important}
.como{background:var(--navy);color:#fff}.como .w{padding-block:52px;display:grid;gap:28px}.como ol{display:grid;gap:22px;counter-reset:p}
.como li b{display:block;font-size:20px;margin-bottom:4px}.como li{color:#e3e7ef}.como li b{color:#fff}
.faq{padding-block:52px 64px;display:grid;gap:24px}details{border-bottom:1px solid var(--line)}summary{padding-block:16px;font-weight:700;font-size:18px;cursor:pointer}details p{padding-bottom:18px;max-width:65ch}
footer{background:var(--white);font-size:15px}footer .w{padding-block:28px;display:flex;flex-wrap:wrap;gap:16px 40px;align-items:center;justify-content:space-between}footer img{width:92px;height:auto}footer p{max-width:44ch}
.barra{position:sticky;bottom:0;background:var(--white);border-top:1px solid var(--line);padding:10px max(18px,3vw) calc(10px + env(safe-area-inset-bottom,0px));display:flex;justify-content:space-between;align-items:center;gap:12px;z-index:5}.barra span{font-size:15px;line-height:1.25}.barra i{font-style:normal}.barra b{display:block;font-size:18px}.barra .go{min-height:48px;padding:8px 20px}
@media(min-width:640px){.datos ul{grid-template-columns:repeat(3,1fr);gap:32px}.como ol{grid-template-columns:repeat(3,1fr);gap:36px}#cotiza{padding:28px}}
@media(min-width:900px){.hero{grid-template-columns:minmax(0,1.05fr) minmax(0,1fr);min-height:520px}.hero .t{padding-left:max(3vw,calc((100vw - 1200px)/2 + 36px));padding-block:56px}.rollos{height:auto}.rollos img{position:absolute;inset:0}
.cot{grid-template-columns:minmax(0,1.35fr) minmax(0,1fr);gap:56px}#cotiza{position:sticky;top:16px;max-height:calc(100vh - 32px);overflow:auto}.barra{display:none!important}.faq{grid-template-columns:1fr 1.8fr}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
'''

JS = r'''
{
const T = __DATOS__, WA = __WA__, EP = __EP__;
const $ = s => document.querySelector(s), $$ = s => document.querySelectorAll(s);
const n = {}, soles = x => 'S/' + x.toLocaleString('en-US');
const rango = (a, b) => a === b ? soles(a) : soles(a) + ' a ' + soles(b);
const plural = x => x + (x === 1 ? ' rollo' : ' rollos');
const track = (ev, p) => { try { gtag('event', ev, p); } catch (_) {} };

function resumen() {
  let rollos = 0, lo = 0, hi = 0, falta = false;
  const items = T.filter(t => n[t.slug]).map(t => {
    const c = n[t.slug]; rollos += c;
    if (t.min) { lo += c * t.min * t.pr; hi += c * t.max * t.pr; } else falta = true;
    return { t, c, precio: t.min ? rango(c * t.min * t.pr, c * t.max * t.pr) : soles(t.pr) + ' el metro' };
  });
  const total = lo ? rango(lo, hi) + (falta ? ' + telas por confirmar' : '') : 'Por confirmar';
  return { items, rollos, total };
}
function pintar() {
  const r = resumen(); $('#listo').hidden = true;
  $('#lista').replaceChildren(...r.items.map(i => {
    const li = document.createElement('li'), a = document.createElement('span'), b = document.createElement('b');
    a.textContent = plural(i.c) + ' de ' + i.t.name; b.textContent = i.precio; li.append(a, b); return li;
  }));
  $('#vacio').hidden = r.rollos > 0; $('#total').hidden = $('.barra').hidden = !r.rollos;
  $('#total b').textContent = r.total; $('.barra b').textContent = r.total; $('.barra i').textContent = plural(r.rollos);
}
$$('.tela').forEach(li => li.addEventListener('click', ev => {
  const b = ev.target.closest('[data-d]'); if (!b) return;
  const s = li.dataset.slug, antes = n[s] || 0; n[s] = Math.max(0, antes + Number(b.dataset.d));
  li.querySelector('output').textContent = n[s]; li.classList.toggle('on', n[s] > 0);
  li.querySelector('[data-d="-1"]').disabled = !n[s];
  if (!antes) track('agregar_rollo', { tela: s });
  pintar();
}));
$$('.chips button').forEach(b => b.addEventListener('click', () => {
  $$('.chips button').forEach(x => x.setAttribute('aria-pressed', x === b));
  $$('.tela').forEach(li => { li.hidden = b.dataset.cat !== 'todas' && li.dataset.cat !== b.dataset.cat; });
}));
$('#form').addEventListener('input', () => { $('#listo').hidden = true; });
$('#form').addEventListener('submit', ev => {
  ev.preventDefault();
  const d = Object.fromEntries(new FormData(ev.target)), r = resumen();
  const lineas = r.items.map(i => '• ' + plural(i.c) + ' de ' + i.t.name + ' (' + i.precio + ')');
  const txt = ['Hola, quiero cotizar telas por rollo.', '', ...(lineas.length ? [...lineas, 'Total aproximado: ' + r.total] : ['Quiero que me ayuden a elegir la tela.']),
    ...(d.nota ? ['Colores o detalles: ' + d.nota] : []), '', 'Nombre: ' + d.nombre, 'Rubro: ' + d.rubro, 'Ciudad: ' + d.ciudad, 'WhatsApp: ' + d.tel,
    ...(d.novedades ? ['Acepto recibir novedades y ofertas por WhatsApp.'] : [])].join('\n');
  const url = 'https://wa.me/' + WA + '?text=' + encodeURIComponent(txt);
  if (EP) fetch(EP, { method: 'POST', keepalive: true, headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({
    nombre: d.nombre, rubro: d.rubro, ciudad: d.ciudad, whatsapp: d.tel, nota: d.nota, novedades: !!d.novedades,
    telas: r.items.map(i => ({ tela: i.t.slug, rollos: i.c })), total: r.rollos ? r.total : null, origen: location.search }) }).catch(() => {});
  track('generate_lead', { origen: 'mayorista', rollos: r.rollos });
  $('#abrir').href = url; $('#listo').hidden = false; window.open(url, '_blank');
  $('#listo').scrollIntoView({ block: 'nearest' });
});
pintar();
}
'''

PREGUNTAS = [
    ('¿Desde cuánto es precio por mayor?', 'Desde un rollo completo. Si necesitas menos, también vendemos desde 1 metro en el <a href="/">catálogo</a>.'),
    ('¿Por qué el precio del rollo es aproximado?', 'Porque el largo puede variar entre un rollo y otro. Antes de pagar te confirmamos los metros exactos y el total.'),
    ('¿Puedo ver la tela antes de comprar?', f'Sí. Te esperamos en {e(C.DIRECCION)}, de lunes a viernes de 10 am a 8 pm y los sábados de 10 am a 5 pm.'),
    ('¿Cómo pago?', 'Con Yape, Plin, transferencia a BCP, Interbank o Caja Piura, o en efectivo en la tienda.'),
]


def write():
    data = json.loads((ROOT / 'catalogo.json').read_text(encoding='utf-8'))
    por_slug = {f['slug']: f for f in data}
    datos = [dict(slug=f['slug'], name=f['name'], pr=f['pr'], min=(rollo(f) or (0, 0))[0], max=(rollo(f) or (0, 0))[1]) for f in data]
    j = lambda x: json.dumps(x, ensure_ascii=False).replace('</', '<\\/')
    js = JS.replace('__DATOS__', j(datos)).replace('__WA__', j(C.WHATSAPP)).replace('__EP__', j(C.MAYORISTAS_ENDPOINT))
    url, og = SITE + PATH, f'{SITE}/img/og-home.jpg'
    ld = json.dumps(bc_ld([('Telas E&M', '/'), ('Por mayor', PATH)]), ensure_ascii=False)
    h = f'''<!doctype html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(TITLE)}</title><meta name="description" content="{e(DESC)}"><link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:locale" content="es_PE"><meta property="og:site_name" content="Telas E&amp;M">
<meta property="og:title" content="{e(TITLE)}"><meta property="og:description" content="{e(DESC)}"><meta property="og:url" content="{url}">
<meta property="og:image" content="{og}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{ld}</script>
{GA}
{ICONS}
{FONTS}
<style>{CSS}</style></head><body>
<header><div class="w"><a href="/"><img src="/img/logo-em-2026.png" alt="E&amp;M Estilos y Tendencias" width="330" height="380"></a><nav><a href="/">Catálogo</a><a href="#cotiza">Cotizar</a></nav></div></header>
<main>
<section class="hero"><div class="t"><h1>Telas por rollo para tu taller o tu marca</h1><p>Elige tus rollos, mira cuánto cuestan y recibe tu cotización por WhatsApp.</p><a class="go" href="#telas">Elegir mis telas</a></div>
<div class="rollos" aria-hidden="true">{''.join(f'<span><img src="/{e(por_slug[s]["hero"])}" alt=""></span>' for s in PORTADA if s in por_slug)}</div></section>
<section class="datos"><ul class="w"><li><b>Más de 30 años en el mercado</b><span>Importamos telas de moda para vestidos, sastre y blusas</span></li><li><b>Desde 1 rollo</b><span>S/1 menos por metro que el precio por menor</span></li><li><b>Lima y provincia</b><span>Entrega en Lima o en la courier que elijas</span></li></ul></section>
<div class="w cot"><section id="telas"><h2>Arma tu pedido</h2><p class="intro">Agrega los rollos que necesitas. Los colores los eliges después con una vendedora.</p>
<div class="chips" role="group" aria-label="Tipo de tela">{''.join(f'<button type="button" data-cat="{k}" aria-pressed="{"true" if k == "todas" else "false"}">{e(l)}</button>' for k, l in CATS)}</div>
<ul>{''.join(fila(f) for f in data)}</ul></section>
<section id="cotiza"><h2>Tu cotización</h2><p id="vacio">Aún no agregas rollos. Si prefieres, déjanos tus datos y te ayudamos a elegir.</p><ul id="lista"></ul>
<div id="total" hidden><b></b><span>Total aproximado, sin envío</span></div>
<form id="form"><label>Nombre<input id="f-nombre" name="nombre" required autocomplete="name"></label>
<label>WhatsApp<input id="f-tel" name="tel" type="tel" required autocomplete="tel" minlength="9"></label>
<label>¿A qué te dedicas?<select id="f-rubro" name="rubro">{''.join(f'<option>{e(r)}</option>' for r in RUBROS)}</select></label>
<label>Ciudad<input id="f-ciudad" name="ciudad" required autocomplete="address-level2"></label>
<label>Colores o detalles (opcional)<textarea id="f-nota" name="nota"></textarea></label>
<label class="chk"><input id="f-nov" type="checkbox" name="novedades" value="1"><span>Quiero recibir telas nuevas y ofertas por WhatsApp. Puedo darme de baja cuando quiera.</span></label>
<button class="go" type="submit">Cotizar por WhatsApp</button><p class="nota">Usamos tus datos para responder esta cotización.</p>
<div id="listo" role="status" hidden><p>Tu cotización está lista. Envía el mensaje en WhatsApp para que te respondamos.</p><a class="go" id="abrir" target="_blank" rel="noopener">Abrir WhatsApp</a></div></form></section></div>
<section class="como"><div class="w"><h2>Qué pasa después</h2><ol><li><b>Confirmamos tu pedido</b>Una vendedora revisa los colores disponibles y los metros exactos de cada rollo.</li><li><b>Pagas</b>Con Yape, Plin, transferencia o en efectivo en la tienda.</li><li><b>Recibes tus rollos</b>Los recoges en Gamarra o los enviamos. Te confirmamos el costo del envío con tu cotización.</li></ol></div></section>
<section class="w faq"><h2>Preguntas frecuentes</h2><div>{''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in PREGUNTAS)}</div></section>
</main>
<footer><div class="w"><img src="/img/logo-em-2026.png" alt="" width="330" height="380" loading="lazy"><p>{e(C.RAZON_SOCIAL)}<br>{e(C.DIRECCION)}<br>WhatsApp +51 981 095 297</p><a href="/libro-de-reclamaciones/">Libro de Reclamaciones</a></div></footer>
<div class="barra" hidden><span><i></i><b></b></span><a class="go" href="#cotiza">Cotizar</a></div>
<script>{js}</script></body></html>'''
    d = ROOT / PATH.strip('/')
    d.mkdir(exist_ok=True)
    (d / 'index.html').write_text(h, encoding='utf-8')
    return PATH, 0.9
