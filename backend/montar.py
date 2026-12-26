"""Junta backend/partes/*.md em backend/index.html. Uso: python3 montar.py
Marcação dos arquivos (simples de propósito):
  @sec id | nome no índice | grupo (ou -) | título | subtítulo      abre um capítulo
  ### título, #### título, - item, **negrito**, `código`, [texto](link), ``` bloco de código ```
  @tab A | B | C   e uma linha por registro (células separadas por " | "), até a primeira linha sem " | ". "@tab#id" dá id ao corpo; linha "e:ar fa >> ..." marca filtro
  @dl  e linhas "termo :: definição"
  @q pergunta  ...  @fq      pergunta que abre e fecha
  @passos ... linhas "* Título :: texto"
  @nota texto    @cuidado texto
  {ar} {lo} {fa} {pa} {de} {co}   etiquetas de estado
Linha que começa com "<" entra como está."""
import pathlib,re,sys,html
A=pathlib.Path(__file__).resolve().parent
E={'ar':'No ar','lo':'Pronto, não publicado','fa':'Falta','pa':'Em parte','de':'Decisão sua','co':'Conferir','ex':'Fora do Hub'}
CL={'co':'ex'}
def ent(t):
    cods=[]
    def g(m): cods.append('<code>'+html.escape(m.group(1),False)+'</code>'); return '\x00%d\x00'%(len(cods)-1)
    t=re.sub(r'`([^`]+)`',g,t)
    t=re.sub(r'\{(ar|lo|fa|pa|de|co|ex)\}',lambda m:'<span class="e %s">%s</span>'%(CL.get(m.group(1),m.group(1)),E[m.group(1)]),t)
    t=re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',t)
    t=re.sub(r'\[([^\]]+)\]\(([^)\s]+)\)',lambda m:'<a href="%s"%s>%s</a>'%(m.group(2),' target="_blank" rel="noopener"' if m.group(2).startswith('http') else '',m.group(1)),t)
    return re.sub(r'\x00(\d+)\x00',lambda m:cods[int(m.group(1))],t)
def bloco(ls,o):
    i=0;n=len(ls)
    while i<n:
        l=ls[i].rstrip()
        if not l: i+=1; continue
        if l.startswith('```'):
            j=i+1
            while not ls[j].startswith('```'): j+=1
            o.append('<pre><code>'+html.escape('\n'.join(ls[i+1:j]),False)+'</code></pre>'); i=j+1; continue
        if l.startswith('@tab'):
            m=re.match(r'@tab(?:#(\S+))? (.*)',l); o.append('<div class="tab"><table><thead><tr>'+''.join('<th>'+ent(c.strip())+'</th>' for c in m.group(2).split(' | '))+'</tr></thead><tbody'+(' id="%s"'%m.group(1) if m.group(1) else '')+'>'); hs=[re.sub(r'\{\w\w\}|[`*]','',c).strip() for c in m.group(2).split(' | ')]; k=len(hs); i+=1
            while i<n and ' | ' in ls[i]:
                r=ls[i].strip(); at=''; x=re.match(r'e:([a-z ]+) >> (.*)',r)
                if x: at=' data-e="%s"'%x.group(1); r=x.group(2)
                cs=r.split(' | ')
                if len(cs)!=k: sys.exit('linha com %d celulas, esperado %d: %s'%(len(cs),k,r[:110]))
                o.append('<tr%s>'%at+''.join('<td data-c="%s">'%html.escape(hs[n2])+ent(c.strip())+'</td>' for n2,c in enumerate(cs))+'</tr>'); i+=1
            o.append('</tbody></table></div>'); continue
        if l=='@dl':
            o.append('<dl class="f">'); i+=1
            while i<n and ' :: ' in ls[i]:
                t,d=ls[i].split(' :: ',1); o.append('<dt>'+ent(t.strip())+'</dt><dd>'+''.join('<p>'+ent(p.strip())+'</p>' for p in d.split(' // '))+'</dd>'); i+=1
            o.append('</dl>'); continue
        if l=='@passos':
            o.append('<ol class="passos">'); i+=1
            while i<n and ls[i].startswith('* '):
                t,d=ls[i][2:].split(' :: ',1); o.append('<li><b>'+ent(t.strip())+'</b>'+''.join('<p>'+ent(p.strip())+'</p>' for p in d.split(' // '))+'</li>'); i+=1
            o.append('</ol>'); continue
        if l.startswith('@q '):
            j=i+1
            while ls[j].strip()!='@fq': j+=1
            o.append('<details><summary>'+ent(l[3:])+'</summary><div>'); bloco(ls[i+1:j],o); o.append('</div></details>'); i=j+1; continue
        if l.startswith('@nota '): o.append('<div class="nota"><p>'+ent(l[6:])+'</p></div>'); i+=1; continue
        if l.startswith('@cuidado '): o.append('<div class="nota cuidado"><p>'+ent(l[9:])+'</p></div>'); i+=1; continue
        m=re.match(r'(#{3,4}) (.*?)(?: \{#(\S+)\})?$',l)
        if m: h='h%d'%len(m.group(1)); o.append('<%s%s>%s</%s>'%(h,' id="%s"'%m.group(3) if m.group(3) else '',ent(m.group(2)),h)); i+=1; continue
        if l.startswith('- '):
            o.append('<ul>')
            while i<n and ls[i].startswith('- '): o.append('<li>'+ent(ls[i][2:].rstrip())+'</li>'); i+=1
            o.append('</ul>'); continue
        if l.startswith('<'): o.append(l); i+=1; continue
        o.append('<p>'+ent(l)+'</p>'); i+=1
partes=sorted((A/'partes').glob('*.md')); o=[]; aberto=False
for p in partes:
    ls=p.read_text(encoding='utf8').split('\n'); buf=[]
    def solta():
        bloco(buf,o); buf.clear()
    for l in ls:
        if l.startswith('@sec '):
            solta()
            if aberto: o.append('</section>')
            i,nome,gr,tit,sub=[x.strip() for x in l[5:].split(' | ')]
            o.append('<section id="%s" data-nome="%s"%s><h2>%s</h2>%s'%(i,nome,'' if gr=='-' else ' data-grupo="%s"'%gr,ent(tit),'<p class="sub">'+ent(sub)+'</p>' if sub!='-' else '')); aberto=True
        else: buf.append(l)
    solta()
if aberto: o.append('</section>')
corpo='\n'.join(o)
ids=re.findall(r'\sid="([^"]+)"',corpo); rep={i for i in ids if ids.count(i)>1}
if rep: sys.exit('id repetido: %s'%rep)
falta={h for h in re.findall(r'href="#([^"]+)"',corpo) if h not in ids}
if falta: sys.exit('link sem destino: %s'%falta)
pag='''<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<title>HubIA: manual do backend</title>
<meta name="description" content="Manual técnico do HubIA para quem cuida do backend, dos dados e da infraestrutura: como está hoje, como o motor de IA roda, o que falta e o que precisa ser decidido.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono&family=IBM+Plex+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="icon" href="../logo-peretto-red.png"><link rel="stylesheet" href="estilo.css"></head><body>
<header class="topo"><div><img src="../logo-peretto-red.png" alt="Peretto &amp; Co."><span class="nome">HubIA, manual do backend</span>
<button id="abre" type="button" aria-expanded="false" aria-controls="lado">Índice</button><a class="volta" href="../">Arquitetura anterior</a></div></header>
<div class="grade"><nav class="lado" id="lado" aria-label="Capítulos"><input id="busca" type="search" placeholder="Buscar: tabela, rota, variável" aria-label="Buscar no manual"><p class="res" id="res" role="status"></p><ol id="indice"></ol></nav>
<main>'''+corpo+'''<p class="rodape">HubIA, Peretto &amp; Co. Escrito em 26/12/2026 a partir do código e de leitura direta do servidor. Fontes e montador nesta mesma pasta: partes/ e montar.py.</p></main></div><script src="pagina.js"></script></body></html>'''
(A/'index.html').write_text(pag,encoding='utf8'); print(len(partes),'partes',len(pag)//1024,'KB',len(re.findall('<section',corpo)),'capitulos')
