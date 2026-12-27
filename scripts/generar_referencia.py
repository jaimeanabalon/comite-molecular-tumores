#!/usr/bin/env python3
"""Genera la página de consulta rápida a partir del repositorio.

Uso: generar_referencia.py SALIDA.html
Incluye las notas revisadas del manual, el manual de NGS, la escala ESCAT y el
índice de literatura. Las notas sin revisar quedan fuera y se informan.
"""
import csv
import json
import re
import sys
from datetime import date
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
MANUAL = "manual-oncologia-molecular"
LISTAS = ("biomarcadores", "tumores", "farmacos", "literatura")
TIPOS = ("apunte", "mapa", "reflexion", "analisis")


def leer_nota(texto):
    """Separa los datos iniciales del cuerpo. Solo admite `clave: valor` y listas `[a, b]`."""
    partes = re.match(r"---\n(.*?)\n---\n(.*)", texto, re.S)
    if not partes:
        raise ValueError("faltan los datos iniciales entre líneas ---")
    datos = {}
    for fila in partes[1].splitlines():
        if not fila.strip():
            continue
        clave, separador, valor = fila.partition(":")
        if not separador:
            raise ValueError(f"línea sin dos puntos: {fila}")
        clave, valor = clave.strip(), valor.strip()
        if clave in LISTAS:
            if valor and not (valor.startswith("[") and valor.endswith("]")):
                raise ValueError(f"{clave} debe ir entre corchetes")
            datos[clave] = [v.strip().strip("\"'") for v in valor[1:-1].split(",") if v.strip()]
        else:
            datos[clave] = valor.strip("\"'")
    if datos.get("tipo") not in TIPOS:
        raise ValueError(f"tipo desconocido: {datos.get('tipo')}")
    return datos, partes[2].strip()


def notas(ids):
    incluidas, borradores = [], []
    for ruta in sorted((RAIZ / MANUAL).glob("*/*.md")):
        if ruta.name in ("plantilla.md", "README.md"):
            continue
        relativa = ruta.relative_to(RAIZ).as_posix()
        try:
            datos, cuerpo = leer_nota(ruta.read_text(encoding="utf-8"))
            faltan = [i for i in datos.get("literatura", []) if i not in ids]
            if faltan:
                raise ValueError(f"no están en el índice: {', '.join(faltan)}")
        except ValueError as error:
            sys.exit(f"{relativa}: {error}")
        if not (datos.get("revisado") and datos.get("revisado_por")):
            borradores.append(relativa)
            continue
        incluidas.append({
            "tipo": datos["tipo"], "titulo": datos.get("titulo") or ruta.stem,
            "resumen": datos.get("resumen", ""), "etiquetas": datos.get("biomarcadores", []),
            "tumores": datos.get("tumores", []), "farmacos": datos.get("farmacos", []),
            "literatura": datos.get("literatura", []), "cuerpo": re.sub(r"\A# .*\n", "", cuerpo),
            "revision": f"Revisado por {datos['revisado_por']} el {datos['revisado']}", "ruta": relativa,
        })
    return incluidas, borradores


def guias():
    ruta = "normativa/manual-interpretacion-ngs.md"
    texto = (RAIZ / ruta).read_text(encoding="utf-8")
    texto = re.sub(r"</?mdtable>\n?", "", texto)
    texto = re.sub(r"<visual>.*?</visual>", "_(Figura no disponible en el archivo de origen.)_", texto)
    trozos = re.split(r"^\*\*\d+\. (.+?)\*\*$", texto, flags=re.M)
    salida = [{"tipo": "guia", "titulo": t, "resumen": "Manual de interpretación de NGS",
               "cuerpo": c.strip().removesuffix("---").strip(), "ruta": ruta}
              for t, c in zip(trozos[1::2], trozos[2::2])]
    ruta = "normativa/escala-escat.md"
    trozos = re.split(r"^## (.+)$", (RAIZ / ruta).read_text(encoding="utf-8"), flags=re.M)
    escat = [{"tipo": "guia", "titulo": titulo, "resumen": resumen,
              "cuerpo": c.split("\n---")[0].strip(), "ruta": ruta}
             for titulo, resumen, c in zip(
                 ("ESCAT: definición de cada nivel", "ESCAT: resumen para la práctica"),
                 ("Niveles I a X, en español e inglés", "Tipo de evidencia y recomendación por nivel"),
                 trozos[2::2])]
    return escat[::-1] + salida


def articulos():
    with open(RAIZ / "literatura/indice.csv", encoding="utf-8", newline="") as archivo:
        filas = list(csv.DictReader(archivo))
    return [{"tipo": "articulo", "id": f["id"], "titulo": f["titulo"],
             "resumen": f"{f['primer_autor']} y cols. {f['revista']}, {f['anio']}",
             "etiquetas": [f["biomarcador"]], "tema": f["tema"], "conclusion": f["conclusion"],
             "doi": f["doi"], "pmid": f["pmid"], "pdf": f["pdf"]} for f in filas]


def generar():
    literatura = articulos()
    propias, borradores = notas({a["id"] for a in literatura})
    datos = json.dumps(propias + guias() + literatura, ensure_ascii=False).replace("<", "\\u003c")
    hoy = date.today()
    return (PAGINA.replace("__FECHA__", f"{hoy.day}/{hoy.month}/{hoy.year}").replace("__DATOS__", datos),
            len(propias), borradores)


PAGINA = r"""<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8">
<title>Manual de oncología molecular</title>
<meta name="claude:search" content="Referencia de consulta rápida en oncología molecular, en español. Tiene un buscador y filtros por tipo de contenido y biomarcador sobre notas, guías de NGS y ESCAT, y un índice de artículos con enlaces a DOI, PubMed y PDF. Encabezado violeta y lista de resultados que se abren en el lugar.">
<meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Figtree:wght@400;500;600;700&display=swap">
<style>
:root{color-scheme:light dark;--bg:light-dark(#fff,#17122a);--ink:light-dark(#1d1633,#efeaf8);--soft:light-dark(#5b5470,#b8afcf);--rule:light-dark(#ddd6ea,#3a3158);--band:light-dark(#3d2a78,#2a1c58);--pink:light-dark(#c42765,#ff86b0);--bar:light-dark(#f7c6d9,#6b2c4d);--panel:light-dark(#f6f2fb,#211a3b)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 Figtree,system-ui,sans-serif;overflow-x:clip}
.wrap{max-width:1180px;margin:auto;padding-inline:max(4vw,16px)}
header{background:var(--band);color:#fff;padding-block:clamp(24px,4vw,44px)}
h1{font-size:clamp(30px,5vw,46px);line-height:1.05;margin:0 0 18px;font-weight:700;text-wrap:balance}
label{display:block;font-weight:500;margin-bottom:6px}
#q{width:100%;height:56px;border:0;border-radius:8px;padding:0 18px;font:500 18px Figtree,system-ui,sans-serif;background:#fff;color:#1d1633}
#q::placeholder{color:#6d6684}
#tipos{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px}
button{font:inherit;color:inherit;cursor:pointer;min-height:44px}
#tipos button{background:none;border:1px solid #a898dc;border-radius:22px;padding:0 16px;color:#fff}
#tipos button[aria-pressed=true]{background:#ffd3e3;border-color:#ffd3e3;color:#3d1230;font-weight:600}
:focus-visible{outline:3px solid #ff86b0;outline-offset:2px}
main{display:grid;grid-template-columns:260px minmax(0,1fr);gap:40px;padding-block:28px 56px}
h2{font-size:18px;margin:0 0 10px}
#marcas button{position:relative;display:flex;justify-content:space-between;gap:10px;align-items:center;width:100%;background:none;border:0;padding:0 10px;text-align:left}
#marcas i{position:absolute;inset:4px auto 4px 0;background:var(--bar);border-radius:4px;z-index:-1}
#marcas{position:relative;z-index:0}
#marcas button[aria-pressed=true]{font-weight:700;box-shadow:inset 0 0 0 2px var(--pink);border-radius:6px}
.nota{color:var(--soft);font-size:14px}
#cuenta{margin:0;font-weight:600}
.sup{display:flex;justify-content:space-between;align-items:center;gap:12px;min-height:44px}
#limpiar{background:none;border:0;color:var(--pink);font-weight:600;text-decoration:underline}
details{border-top:1px solid var(--rule)}
summary{list-style:none;cursor:pointer;padding:14px 4px;display:grid;gap:2px}
summary::-webkit-details-marker{display:none}
summary:hover b{color:var(--pink)}
summary b{font-size:17px;line-height:1.35;font-weight:600;overflow-wrap:anywhere}
summary span{color:var(--soft);font-size:14px}
.tipo{color:var(--pink);font-weight:600}
.cuerpo{background:var(--panel);border-radius:8px;padding:6px 18px 16px;margin-bottom:18px;overflow-wrap:anywhere}
.cuerpo>*{max-width:70ch}.cuerpo>.scroll{max-width:none}
.cuerpo h2,.cuerpo h3{margin:20px 0 6px;font-size:17px}
.cuerpo hr{display:none}
.scroll{overflow-x:auto}
table{border-collapse:collapse;font-size:14px;width:100%;overflow-wrap:normal}
td,th{border-bottom:1px solid var(--rule);padding:8px 10px 8px 0;text-align:left;vertical-align:top;min-width:110px}
a{color:var(--pink)}
.enlaces{display:flex;flex-wrap:wrap;gap:4px 20px}.enlaces a{padding-block:10px;font-weight:600}
#vacio{background:var(--panel);border-radius:8px;padding:20px}
@media(max-width:760px){main{grid-template-columns:minmax(0,1fr);gap:20px;padding-top:20px}
#marcas{display:flex;overflow-x:auto;gap:8px;padding:3px}#marcas button{flex:none;width:auto;border:1px solid var(--rule);border-radius:22px;padding:0 14px}#marcas i{display:none}#marcas button[aria-pressed=true]{border-radius:22px}}
</style></head><body>
<header><div class="wrap"><h1>Manual de oncología molecular</h1>
<label for="q">Buscar un gen, tumor, fármaco, autor o concepto</label>
<input id="q" type="search" autocomplete="off" placeholder="Por ejemplo: MET, VAF, ESCAT">
<div id="tipos" role="group" aria-label="Tipo de contenido"></div></div></header>
<main class="wrap"><aside><h2>Por biomarcador</h2><div id="marcas"></div>
<p class="nota">En los artículos, el biomarcador viene de la carpeta donde estaba el PDF o lo propuso Claude según el tema. Aún no se revisa uno por uno.</p></aside>
<section><div class="sup"><p id="cuenta" role="status"></p><button id="limpiar" hidden>Limpiar filtros</button></div>
<div id="lista"></div>
<p class="nota">Contenido del repositorio al __FECHA__. Material de apoyo para el comité: confirma cada dato en su fuente antes de usarlo en una decisión clínica.</p></section></main>
<script type="application/json" id="datos">__DATOS__</script>
<script src="https://cdn.jsdelivr.net/npm/marked@12.0.2/marked.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/dompurify@3.1.6/dist/purify.min.js"></script>
<script>
{
const $=i=>document.getElementById(i),REPO='https://github.com/jaimeanabalon/comite-molecular-tumores/blob/main/';
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';');
const norm=s=>s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'');
const datos=JSON.parse($('datos').textContent);
const NOMBRE={apunte:'Apunte',mapa:'Mapa conceptual',reflexion:'Reflexión',analisis:'Análisis crítico',guia:'Guía',articulo:'Artículo'};
const NOTAS=['apunte','mapa','reflexion','analisis'];
const GRUPOS=[['todo','Todo',()=>true],['notas','Notas del manual',d=>NOTAS.includes(d.tipo)],['guia','Guías',d=>d.tipo==='guia'],['articulo','Artículos',d=>d.tipo==='articulo']];
const IGUALES=[['her2','erbb2'],['dmmr','msi'],['pi3k','pik3ca']];
const SIN=['general','sin clasificar'];
const porId=Object.fromEntries(datos.filter(d=>d.id).map(d=>[d.id,d]));
for(const d of datos){d.t=norm(d.titulo+' '+(d.etiquetas||[]).join(' '));
  d.todo=d.t+' '+norm([d.resumen,d.tema,d.conclusion,d.cuerpo,d.id,d.doi,d.pmid,...(d.tumores||[]),...(d.farmacos||[])].filter(Boolean).join(' '))}
const est={tipo:'todo',marca:''};
const grupo=()=>GRUPOS.find(g=>g[0]===est.tipo)[2];
const variantes=p=>(IGUALES.find(g=>g.includes(p))||[p]);

function buscar(){
  const ps=norm($('q').value).split(/\s+/).filter(Boolean).map(variantes);
  // Palabra completa si existe; si no, comienzo de palabra. Así "MET" no trae "metastásico".
  const pruebas=ps.map(v=>{const r=fin=>new RegExp('(?<![a-z0-9])(?:'+v.map(p=>p.replace(/[.*+?^${}()|[\]\\/]/g,'\\$&')).join('|')+')'+fin);const c=r('(?![a-z0-9])');return datos.some(d=>c.test(d.todo))?c:r('')});
  const r=datos.filter(d=>grupo()(d)&&(!est.marca||(d.etiquetas||[]).includes(est.marca))&&pruebas.every(p=>p.test(d.todo)));
  const puntos=d=>pruebas.filter(p=>p.test(d.t)).length;
  return ps.length?r.sort((a,b)=>puntos(b)-puntos(a)):r;
}
function enlace(u,t){return /^https:/.test(u)?`<a href="${esc(u)}" target="_blank" rel="noopener">${t}</a>`:''}
function cuerpo(d){
  if(d.tipo==='articulo')return `<p>${d.conclusion?esc(d.conclusion):'Aún sin conclusión del comité.'}</p><p class="nota">${esc(d.id)}. Tema: ${esc(d.tema)}. Biomarcador: ${esc(d.etiquetas[0])}.</p><div class="enlaces">${d.doi?enlace('https://doi.org/'+d.doi,'Artículo original'):''}${d.pmid?enlace('https://pubmed.ncbi.nlm.nih.gov/'+d.pmid+'/','PubMed'):''}${enlace(d.pdf,'PDF en Drive')}</div>`;
  const f=[['Tumores',d.tumores],['Fármacos',d.farmacos],['Biomarcadores',d.etiquetas]].filter(x=>x[1]?.length).map(x=>`${x[0]}: ${esc(x[1].join(', '))}. `).join('');
  const l=(d.literatura||[]).map(i=>porId[i]).filter(Boolean).map(a=>`<li>${enlace('https://doi.org/'+a.doi,esc(a.titulo))} ${esc(a.resumen)}</li>`).join('');
  return DOMPurify.sanitize(marked.parse(d.cuerpo))+(l?`<h3>Literatura</h3><ul>${l}</ul>`:'')+`<p class="nota">${f}${esc(d.revision||'')}</p><div class="enlaces">${enlace(REPO+d.ruta,'Ver en GitHub')}</div>`;
}
async function mapas(el){
  const bs=[...el.querySelectorAll('code.language-mermaid')];if(!bs.length)return;
  if(!window.mermaid)await new Promise((ok,no)=>{const s=document.createElement('script');s.src='https://cdn.jsdelivr.net/npm/mermaid@10.9.1/dist/mermaid.min.js';s.onload=ok;s.onerror=no;document.head.append(s)});
  mermaid.initialize({startOnLoad:false,theme:getComputedStyle(document.body).colorScheme==='dark'?'dark':'neutral'});
  for(const b of bs){const n=document.createElement('div');n.className='scroll';n.innerHTML=(await mermaid.render('m'+Math.random().toString(36).slice(2),b.textContent)).svg;b.parentElement.replaceWith(n)}
}
function abrir(e){
  const x=e.target;if(!x.open||x.dataset.listo)return;x.dataset.listo=1;
  const c=document.createElement('div');c.className='cuerpo';c.innerHTML=cuerpo(datos[x.dataset.i]);
  c.querySelectorAll('table').forEach(t=>{const w=document.createElement('div');w.className='scroll';t.replaceWith(w);w.append(t)});
  const base=REPO+(datos[x.dataset.i].ruta||'');
  c.querySelectorAll('a[href]').forEach(a=>{a.href=new URL(a.getAttribute('href'),base);a.target='_blank';a.rel='noopener'});
  x.append(c);mapas(c).catch(()=>{});
}
function pintar(){
  const r=buscar();
  $('tipos').innerHTML=GRUPOS.map(([k,n,f])=>`<button data-k="${k}" aria-pressed="${est.tipo===k}">${n} (${datos.filter(f).length})</button>`).join('');
  const c={};for(const d of datos)if(grupo()(d))for(const m of d.etiquetas||[])if(!SIN.includes(m))c[m]=(c[m]||0)+1;
  if(est.marca&&!c[est.marca])c[est.marca]=0;
  const ms=Object.entries(c).sort((a,b)=>b[1]-a[1]||a[0].localeCompare(b[0],'es')),max=Math.max(1,...ms.map(m=>m[1]));
  $('marcas').innerHTML=ms.map(([m,n])=>`<button data-m="${esc(m)}" aria-pressed="${est.marca===m}"><i style="width:${n/max*100}%"></i><span>${esc(m)}</span><span>${n}</span></button>`).join('')||'<p class="nota">Este tipo de contenido aún no tiene biomarcadores.</p>';
  $('cuenta').textContent=r.length===1?'1 resultado':r.length+' resultados';
  $('limpiar').hidden=!($('q').value||est.marca||est.tipo!=='todo');
  $('lista').innerHTML=r.map(d=>`<details data-i="${datos.indexOf(d)}"><summary><b>${esc(d.titulo)}</b><span><span class="tipo">${NOMBRE[d.tipo]}</span>. ${esc(d.resumen)}</span></summary></details>`).join('')||
    `<p id="vacio">${est.tipo==='notas'&&!datos.some(GRUPOS[1][2])?'Todavía no hay notas revisadas. Aparecerán aquí cuando se agreguen al manual y alguien las revise.':'Nada coincide con esta búsqueda. Prueba con menos palabras o limpia los filtros.'}</p>`;
}
$('lista').addEventListener('toggle',abrir,true);
$('q').addEventListener('input',pintar);
$('tipos').addEventListener('click',e=>{const b=e.target.closest('button');if(b){est.tipo=b.dataset.k;pintar();$('tipos').querySelector(`[data-k=${est.tipo}]`).focus()}});
$('marcas').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;const s=$('marcas').scrollLeft;est.marca=est.marca===b.dataset.m?'':b.dataset.m;pintar();$('marcas').scrollLeft=s;[...$('marcas').children].find(x=>x.dataset.m===b.dataset.m)?.focus({preventScroll:true})});
$('limpiar').addEventListener('click',()=>{$('q').value='';est.tipo='todo';est.marca='';pintar();$('q').focus()});
pintar();
}
</script></body></html>
"""


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    pagina, incluidas, borradores = generar()
    Path(sys.argv[1]).write_text(pagina, encoding="utf-8")
    print(f"{incluidas} notas revisadas incluidas, {len(borradores)} borradores fuera.")
    for ruta in borradores:
        print(f"  borrador: {ruta}")
