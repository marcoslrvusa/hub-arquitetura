import re
svg=open('arquitetura-hub-2026-12.svg').read().replace('width="1600" height="1900"','style="width:100%;height:auto"')
md=open('senior_pub.md').read()
i=md.index('> **Convenção.**'); body=md[i:]
callout,rest=body.split('\n\n',1)
callout=callout.lstrip('> ').replace('**Convenção.**','<b>Sobre este documento.</b>')
callout=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',callout); callout=re.sub(r'\*(.+?)\*',r'<i>\1</i>',callout)
rest=rest.replace('\n---\n','\n').replace('</script','<\\/script')
CSS='''
:root{--bg:#F7F7F7;--paper:#fff;--line:#E7E7E7;--line2:#F0F0F0;--ink:#1E2124;--ink2:#4B5054;--mute:#8A8F94;--gold:#E50914;--gold-d:#B00710;--gold-l:#FDECEC;--gold-ll:#FEF8F8;--red:#B3261E;--red-l:#FBECEC;--green:#0E8420;--green-l:#EAF6EC;--amber:#B26A00;--amber-l:#FBF1E3;--r:14px}
*{box-sizing:border-box;margin:0;padding:0}html{scroll-behavior:smooth;scroll-padding-top:76px}
body{background:var(--bg);color:var(--ink);font:400 16px/1.6 'IBM Plex Sans',system-ui,sans-serif;-webkit-font-smoothing:antialiased}
em{font-style:normal;color:var(--gold-d)}a{color:var(--gold-d)}.wrap{max-width:1120px;margin:0 auto;padding:0 28px}
.top{position:sticky;top:0;z-index:30;background:rgba(247,247,247,.9);backdrop-filter:blur(10px);border-bottom:1px solid var(--line)}
.top:before{content:"";position:absolute;left:0;right:0;top:0;height:3px;background:linear-gradient(90deg,#560303,#7A0A02 40%,#FB2E0A)}
.top .wrap{display:flex;align-items:center;gap:22px;height:62px;max-width:1280px}
.lock img{height:26px;display:block}
nav{display:flex;gap:4px;margin-left:auto;overflow-x:auto;scrollbar-width:none}nav::-webkit-scrollbar{display:none}
nav a{font-size:13px;font-weight:600;color:var(--ink2);text-decoration:none;padding:7px 11px;border-radius:999px;white-space:nowrap}
nav a:hover{background:var(--gold-l);color:var(--ink)}nav a b{color:var(--gold-d);font-weight:700;margin-right:4px}
.modo{display:inline-flex;background:#fff;border:1.5px solid var(--gold);border-radius:999px;padding:3px;flex:none}
.modo button{border:0;background:transparent;font:700 13px 'IBM Plex Sans';color:var(--gold-d);padding:8px 16px;border-radius:999px;cursor:pointer;white-space:nowrap}
.modo button.on{background:var(--gold);color:#fff}
.hero{position:relative;padding:76px 0 40px;overflow:hidden}
.hero:before{content:"";position:absolute;right:-180px;top:-200px;width:620px;height:620px;border-radius:50%;background:radial-gradient(closest-side,rgba(229,9,20,.10) 0%,rgba(229,9,20,0) 70%)}
.hero svg.chev{position:absolute;right:40px;top:70px;width:300px;opacity:.3}
.kick{display:flex;align-items:center;gap:12px;font-size:12px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--gold-d)}.kick:before{content:"";width:28px;height:1.5px;background:var(--gold)}
.hero h1{position:relative;font-size:clamp(38px,6vw,64px);line-height:1.04;font-weight:700;letter-spacing:-.025em;margin:22px 0 20px;max-width:860px}
.hero .lead{position:relative;font-size:19px;color:var(--ink2);max-width:700px}
.meta{position:relative;display:flex;flex-wrap:wrap;gap:10px 28px;margin-top:26px;font-size:14px;color:var(--mute)}.meta b{color:var(--ink2);font-weight:500}
.cta{position:relative;display:inline-flex;align-items:center;gap:10px;margin-top:28px;background:var(--gold);color:#fff;border:0;border-radius:999px;padding:14px 24px;font:700 15px 'IBM Plex Sans';cursor:pointer;box-shadow:0 8px 24px rgba(229,9,20,.28)}
.cta:hover{background:var(--gold-d)}
.cta2{position:relative;display:inline-block;margin:28px 0 0 10px;border:1.5px solid var(--gold);color:var(--gold-d);border-radius:999px;padding:12px 22px;font:700 15px 'IBM Plex Sans';text-decoration:none}.cta2:hover{background:var(--gold-l)}
.kpis{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin-top:42px;position:relative}
.kpi{background:var(--paper);border:1px solid var(--line);border-radius:var(--r);padding:22px}
.kpi .num{font-size:40px;font-weight:700;letter-spacing:-.03em;line-height:1}.kpi .num small{font-size:18px;color:var(--mute);margin-left:2px}
.kpi p{font-size:14px;color:var(--ink2);margin-top:10px;line-height:1.45}.kpi span{display:block;font-size:12px;color:var(--mute);margin-top:8px}
.thesis{margin-top:22px;background:var(--gold-ll);border:1px solid var(--gold-l);border-radius:var(--r);padding:22px 26px;display:flex;gap:18px;align-items:flex-start;position:relative}
.thesis .qm{font:700 44px/1 'IBM Plex Sans';color:var(--gold)}.thesis p{font:600 19px/1.5 'IBM Plex Sans'}
.agenda{display:grid;grid-template-columns:repeat(5,1fr);gap:10px;margin-top:22px}
.ag{border-top:2px solid var(--gold);padding-top:12px}.ag b{display:block;font:700 13px 'IBM Plex Sans';color:var(--gold-d)}.ag strong{display:block;font:700 15px/1.3 'IBM Plex Sans';margin:3px 0}.ag span{font-size:13px;color:var(--mute)}
section.s{padding:64px 0 6px}
.sh{display:grid;grid-template-columns:72px 1fr;gap:6px 18px;margin-bottom:26px;align-items:start}
.sh .n{font:700 15px 'IBM Plex Sans';color:var(--gold-d);border:1.5px solid var(--gold);border-radius:999px;width:46px;height:46px;display:grid;place-items:center;margin-top:4px}
.sh h2{font-size:clamp(26px,3.4vw,38px);line-height:1.12;font-weight:700;letter-spacing:-.02em}
.sh p{grid-column:2;color:var(--ink2);font-size:17px;max-width:760px}
.body{padding-left:90px}
.body h3{font-size:19px;font-weight:700;letter-spacing:-.01em;margin:30px 0 6px}
.body p,.body li{color:var(--ink2)}.body strong{color:var(--ink)}
.card{background:var(--paper);border:1px solid var(--line);border-radius:var(--r);padding:20px 22px;margin:14px 0;overflow:auto}
.body table{width:100%;border-collapse:collapse;font-size:14px}
.body th{font:700 11.5px 'IBM Plex Sans';letter-spacing:.08em;text-transform:uppercase;color:var(--mute);text-align:left;padding:0 10px 10px;border-bottom:1px solid var(--line)}
.body td{padding:11px 10px;border-bottom:1px solid var(--line2);vertical-align:top;color:var(--ink2)}.body td:first-child{color:var(--ink);font-weight:500}.body tr:last-child td{border-bottom:0}
.body code{background:var(--bg);padding:.1em .38em;border-radius:4px;font-size:.88em}
.body blockquote{margin:14px 0;background:var(--gold-ll);border:1px solid var(--gold-l);border-radius:var(--r);padding:14px 18px}
.mermaid{text-align:center}
.take{margin:16px 0;padding-top:14px;border-top:1px dashed var(--line);font-size:15px}
.fig{background:var(--paper);border:1px solid var(--line);border-radius:var(--r);padding:12px;margin:22px 0;cursor:zoom-in;position:relative}
.fig:after{content:"Clique para ampliar";position:absolute;right:16px;top:14px;font:700 11px 'IBM Plex Sans';background:var(--ink);color:#fff;padding:4px 10px;border-radius:999px}
footer{padding:60px 0 80px;color:var(--mute);font-size:13px;text-align:center}
.lb{position:fixed;inset:0;background:rgba(5,5,5,.86);z-index:100;display:none;overflow:auto;padding:30px}.lb.on{display:block}
.lb .c{background:var(--bg);border-radius:14px;padding:14px;width:1700px}.lb .x{position:fixed;right:22px;top:16px;background:#fff;border:0;border-radius:99px;width:40px;height:40px;font-size:20px;cursor:pointer;z-index:101}
/* visão Drawflow */
#flow,#api{display:none}body.flow #flow{display:block}body.flow #docv,body.api #docv{display:none}body.api #api{display:block}body.flow nav,body.api nav{display:none}#api iframe{width:100%;height:calc(100vh - 65px);border:0;background:#fff;display:block}
.fv{position:relative;height:calc(100vh - 65px);min-height:560px}
.fcv{position:absolute;inset:0;background:#fff;background-image:radial-gradient(#dcdcdc 1px,transparent 1px);background-size:22px 22px;overflow:hidden}
#df{position:absolute;inset:0}
.fct{position:absolute;left:16px;top:14px;z-index:5;display:flex;gap:8px;align-items:center;flex-wrap:wrap}
.fct button{border:1px solid var(--line);background:#fff;border-radius:8px;width:34px;height:34px;font:700 16px 'IBM Plex Sans';cursor:pointer}
.fct .leg{display:flex;gap:12px;background:#fff;border:1px solid var(--line);border-radius:999px;padding:7px 14px;font-size:12px;color:var(--ink2);flex-wrap:wrap}
.fct .leg i{display:inline-block;width:10px;height:10px;border-radius:3px;margin-right:5px;vertical-align:-1px}
.pn{position:absolute;left:16px;bottom:16px;width:min(760px,calc(100% - 32px));max-height:42%;background:var(--paper);border:1px solid var(--line);border-radius:var(--r);padding:18px 22px;overflow:auto;box-shadow:0 10px 30px rgba(0,0,0,.10);z-index:6}
.pn .k{font:700 11px 'IBM Plex Sans';letter-spacing:.12em;text-transform:uppercase;color:var(--gold-d)}.pn h3{font-size:20px;line-height:1.2;margin:6px 0 8px;letter-spacing:-.02em}
.pn p,.pn li{font-size:14px;color:var(--ink2)}.pn ul{padding-left:18px;margin:8px 0}.pn .est{display:inline-block;font:700 11px 'IBM Plex Sans';padding:3px 10px;border-radius:999px;margin-top:6px}
.est.ok{background:var(--green-l);color:var(--green)}.est.dev{background:var(--amber-l);color:var(--amber)}.est.ind{background:var(--gold-l);color:var(--gold-d)}
.drawflow .drawflow-node{width:150px;padding:0;border-radius:12px;border:1.5px solid var(--line);background:#fff;box-shadow:0 2px 8px rgba(0,0,0,.05);color:var(--ink);cursor:pointer}
.drawflow .drawflow-node.selected,.drawflow .drawflow-node:hover{border-color:var(--gold);box-shadow:0 6px 18px rgba(229,9,20,.18)}
.drawflow .drawflow-node .drawflow_content_node{width:100%;display:block}
.nd{padding:11px 13px 12px}.nd i{display:block;font:700 9.5px 'IBM Plex Sans';font-style:normal;letter-spacing:.12em;text-transform:uppercase;color:var(--mute);margin-bottom:3px}
.nd b{display:block;font:700 15px/1.25 'IBM Plex Sans'}.nd span{display:block;font-size:12px;color:var(--ink2);margin-top:3px;line-height:1.35}
.drawflow .drawflow-node.etapa{border-left:5px solid var(--gold)}.drawflow .drawflow-node.etapa .nd i{color:var(--gold-d)}
.drawflow .drawflow-node.fonte{background:#fafafa}.drawflow .drawflow-node.humano{background:var(--ink);color:#fff;border-color:var(--ink)}.drawflow .drawflow-node.humano .nd b{color:#fff}.drawflow .drawflow-node.humano .nd span{color:#cfd3d6}.drawflow .drawflow-node.humano .nd i{color:#FB2E0A}
.drawflow .drawflow-node.dev{border:1.5px dashed var(--amber);background:var(--amber-l)}.drawflow .drawflow-node.ind{border-left:5px solid var(--green)}
.drawflow .drawflow-node .input,.drawflow .drawflow-node .output{width:11px;height:11px;border:2px solid var(--gold);background:#fff}
.drawflow .connection .main-path{stroke:#9aa0a5;stroke-width:2px}.drawflow .connection .main-path:hover{stroke:var(--gold)}
@media(max-width:900px){.pn{position:static;max-height:none;width:auto;margin:10px}.body{padding-left:0}.kpis,.agenda{grid-template-columns:repeat(2,1fr)}.sh{grid-template-columns:1fr}.sh p{grid-column:1}nav{display:none}.fv{height:auto}.fcv{position:relative;height:70vh}}
@media print{.top,#flow,.cta{display:none}}
'''
PAGE='''<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow">
<title>Arquitetura de dados e contexto do Hub · Peretto &amp; Co.</title>
<meta name="description" content="Arquitetura de dados e contexto do Hub de agentes da Peretto &amp; Co (modelo C4), com visão em Drawflow.">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%23E50914'/%3E%3Ctext x='32' y='44' font-family='Arial' font-size='34' font-weight='bold' fill='%23fff' text-anchor='middle'%3EP%3C/text%3E%3C/svg%3E">
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/drawflow@0.0.59/dist/drawflow.min.css">
<style>'''+CSS+'''</style></head><body class="flow">
<header class="top"><div class="wrap"><div class="lock"><img src="logo-peretto-red.png" alt="Peretto &amp; Co."></div>
<nav id="nav"></nav>
<div class="modo" id="modo"><button class="on" data-m="flow">Framework visual (Drawflow)</button><button data-m="doc">Documentação</button><button data-m="api">API &amp; MCP</button></div></div></header>
<div id="docv">
<div class="hero"><div class="wrap">
<svg class="chev" viewBox="0 0 300 220" fill="none" stroke="#E50914" stroke-width="1.3" aria-hidden="true"><path d="M10 30 L80 110 L10 190"/><path d="M60 30 L130 110 L60 190" opacity=".7"/><path d="M110 30 L180 110 L110 190" opacity=".45"/><path d="M160 30 L230 110 L160 190" opacity=".25"/></svg>
<div class="kick">Hub de agentes · Arquitetura · versão 1.1 · dezembro de 2026</div>
<h1>Arquitetura de dados e <em>contexto</em> do Hub.</h1>
<p class="lead">Como o contexto chega ao agente, para onde vão os dados e quem decide o quê. Sempre com as permissões de quem pergunta, e com o humano como decisor do que sai.</p>
<div class="meta"><span><b>Peretto &amp; Co.</b> · Hub PIA 1.1.0</span><span>Método: <b>C4</b>, ameaças, qualidade e decisões (ADR)</span><span>Metas aqui são <b>propostas</b></span></div>
<button class="cta" id="cta">Ver framework visual →</button> <a class="cta2" href="#s0">Para a liderança: o que proteger ↓</a>
<div class="kpis"><div class="kpi"><div class="num">6</div><p>passos do contexto até a saída</p><span>identidade → carteira → coleta → dossiê → modelo → rascunho</span></div><div class="kpi"><div class="num">2<small>+1</small></div><p>bancos operacionais, mais o Ekyte</p><span>PROD (execução e memória) e DADOS (operação)</span></div><div class="kpi"><div class="num">3</div><p>níveis de autonomia do agente</p><span>sozinho · rascunho · sempre humano</span></div><div class="kpi"><div class="num">5</div><p>decisões em aberto, com dono a definir</p><span>modelos, retenção, secrets, verba, fonte única</span></div></div>
<div class="thesis"><span class="qm">“</span><p>O contexto é produto, não prompt: cada resposta do agente nasce de fatos com fonte e data, recortados pela carteira de quem pergunta.</p></div>
<div class="note" style="margin-top:16px;font-size:14px;color:var(--ink2)">'''+callout+'''</div>
<div class="agenda"><div class="ag"><b>01</b><strong>Visão e contexto</strong><span>objetivo e qualidade</span></div><div class="ag"><b>02</b><strong>Arquitetura</strong><span>C4 e integrações</span></div><div class="ag"><b>03</b><strong>Dados</strong><span>fontes, classes, fluxo</span></div><div class="ag"><b>04</b><strong>Segurança e qualidade</strong><span>ameaças e metas</span></div><div class="ag"><b>05</b><strong>Decisões e roteiro</strong><span>ADR, donos, prazos</span></div></div>
</div></div>
<main class="wrap"><div class="fig" id="fig">'''+svg+'''</div><div id="doc"></div></main>
<footer>Peretto &amp; Co. · documento de arquitetura · versão 1.1</footer></div>
<div id="flow"><div class="fv"><div class="fcv" id="fcv"><div class="fct"><button id="zi" title="Mais zoom">+</button><button id="zo" title="Menos zoom">−</button><button id="zf" title="Ajustar" style="width:auto;padding:0 12px;font-size:13px">Ajustar</button>
<div class="leg"><span><i style="background:#E50914"></i>etapa do contexto</span><span><i style="background:#cfcfcf"></i>fonte de dados</span><span><i style="background:#1E2124"></i>humano decide</span><span><i style="background:#0E8420"></i>conexão individual</span><span><i style="background:#FBF1E3;border:1px dashed #B26A00"></i>em desenvolvimento</span></div></div><div id="df"></div></div>
<aside class="pn" id="pn"><div class="k">Framework</div><h3>Clique em uma caixa</h3><p>Leia da esquerda para a direita: quem pergunta, quais clientes são dela, de onde vêm os fatos, o que o modelo recebe e quem decide o que sai. A linha de volta mostra a aprovação virando memória do cliente.</p></aside></div></div>
<div id="api"><iframe id="apif" title="API e MCP do Hub" loading="lazy"></iframe></div>
<div class="lb" id="lb"><button class="x" id="lbx" aria-label="Fechar">×</button><div class="c" id="lbc"></div></div>
<script type="text/plain" id="md">'''+rest+'''</script>
<script src="https://cdn.jsdelivr.net/npm/marked@12/marked.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/mermaid@10/dist/mermaid.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/drawflow@0.0.59/dist/drawflow.min.js"></script>
<script>
var raw=document.createElement("div");raw.innerHTML=marked.parse(document.getElementById("md").textContent);
var doc=document.getElementById("doc"),cur=null,short={0:"Liderança",1:"Sumário",2:"Contexto",3:"Arquitetura",4:"Dados",5:"Fluxos",6:"Ameaças",7:"Qualidade",8:"Dados de uso",9:"Decisões",10:"Operação",11:"Roteiro",12:"Em aberto",13:"Glossário"},nav="";
[].slice.call(raw.childNodes).forEach(function(el){
 if(el.tagName==="H2"){var m=el.textContent.match(/^(\\d+)\\.\\s*(.*)$/),n=m?m[1]:"",t=m?m[2]:el.textContent;
  cur=document.createElement("section");cur.className="s";cur.id="s"+n;
  cur.innerHTML='<div class="sh"><div class="n">'+(n.length<2?"0"+n:n)+'</div><h2>'+t+'</h2></div><div class="body"></div>';doc.appendChild(cur);
  nav+='<a href="#s'+n+'"><b>'+(n.length<2?"0"+n:n)+'</b>'+(short[+n]||t)+'</a>';return;}
 if(!cur)return;var b=cur.querySelector(".body");
 if(el.tagName==="TABLE"){var c=document.createElement("div");c.className="card";c.appendChild(el);b.appendChild(c);}
 else if(el.tagName==="PRE"&&el.querySelector("code.language-mermaid")){var c2=document.createElement("div");c2.className="card";var d=document.createElement("div");d.className="mermaid";d.textContent=el.textContent;c2.appendChild(d);b.appendChild(c2);}
 else if(el.nodeType===1){b.appendChild(el);} });
document.getElementById("nav").innerHTML=nav;
try{mermaid.initialize({startOnLoad:false,theme:"base",securityLevel:"strict",themeVariables:{fontFamily:"IBM Plex Sans, sans-serif",primaryColor:"#FDECEC",primaryBorderColor:"#E50914",primaryTextColor:"#1E2124",lineColor:"#4B5054",secondaryColor:"#F7F7F7",tertiaryColor:"#fff"}});}catch(e){}
var mmDone=false;function renderMm(){if(mmDone)return;mmDone=true;try{mermaid.run({querySelector:".mermaid"}).catch(function(){})}catch(e){}}
var lb=document.getElementById("lb");document.getElementById("fig").onclick=function(){document.getElementById("lbc").innerHTML=document.getElementById("fig").innerHTML;lb.classList.add("on")};
document.getElementById("lbx").onclick=function(){lb.classList.remove("on")};lb.onclick=function(e){if(e.target===lb)lb.classList.remove("on")};
/* ---------- Drawflow ---------- */
var INFO={
 pessoa:{k:"Entrada",t:"Pessoa",e:"ok",p:"Time, coordenador ou admin, pelo navegador. Entra com sessão; a identidade é entregue ao Hub pelo gateway.",l:["Coordenador vê a fila única","Admin também só vê a própria carteira ('Ver como' para exceção)"]},
 term:{k:"Entrada",t:"Agente de terminal",e:"ok",p:"Claude Code, OpenCode, Cursor. Conecta por servidor MCP ou API REST com token pessoal.",l:["Só o hash do token é guardado","Escrita só como rascunho de ata","Permissões iguais às do dono do token"]},
 ident:{k:"Etapa 1",t:"Identidade",e:"ok",p:"Responde 'quem está perguntando'. Sem identidade, a API responde 401.",l:["Sessão por cookie para pessoas","Token pessoal para agentes","Auditoria das ações sensíveis"]},
 cart:{k:"Etapa 2",t:"Carteira",e:"ok",p:"Recorta tudo pelos clientes da pessoa: atribuídos mais os serviços em que ela atua. Nega por padrão.",l:["Falha ao resolver = lista vazia, nunca 'todos'","Cache curto do escopo","Cada fonte abaixo herda este recorte"]},
 cofre:{k:"Conexões",t:"Cofre de conexões",e:"ind",p:"Cada pessoa gera o secret no painel de API da própria ferramenta e cadastra no Hub; a tecnologia pode deixar pré-configurado quando o acesso for compartilhado e seguro.",l:["Conexão individual e isolada entre usuários","MCP de outra pessoa é bloqueado no turno do agente","Proteção e rotação do secret: decisão em aberto"]},
 dados:{k:"Fonte",t:"Banco DADOS",e:"ok",p:"Operação: catálogo de clientes e serviços, check-ins, atas e auditoria.",l:["Origem do dado é a operação V4","O Hub lê e grava rascunhos e auditoria"]},
 prod:{k:"Fonte",t:"Banco PROD",e:"ok",p:"Execução e memória: rotinas, aprovações e memória vetorial dos agentes.",l:["Fila única do coordenador","Decisões viram memória do cliente"]},
 ekyte:{k:"Fonte",t:"Ekyte",e:"ok",p:"Tarefas e 'executado'. O Hub só lê; criar ou alterar tarefa nunca é feito por agente.",l:["Token por workspace","'Combinado sem tarefa' = 'sem evidência', nunca 'não foi feito'"]},
 midia:{k:"Fonte",t:"Mídia e Tráfego",e:"ok",p:"Performance de campanhas, metas e orçamentos, em leitura.",l:["Meta Ads e Google Ads: leitura","Escrita direta: em desenvolvimento"]},
 mcp:{k:"Fonte",t:"Conectores MCP",e:"ind",p:"Google Drive, Ekyte, Meta, Google Ads, GA4, HubSpot, Kommo, Shopify, Tray e qualquer MCP de rede, sempre com a credencial da própria pessoa.",l:["Só servidores de rede; sem executar comando local","Bloqueio de endereços internos (SSRF)","Limite de tamanho e tempo por chamada","Em uso: Ekyte e resumo no Chat; os demais previstos"]},
 coleta:{k:"Etapa 3",t:"Coleta",e:"ok",p:"Reúne fatos com fonte e data. Erro de fonte aparece como erro, não como 'sem dados'.",l:["Nunca inventa número: vem do banco ou do Ekyte","Memória do cliente entra aqui (decisões anteriores)"]},
 dossie:{k:"Etapa 4",t:"Dossiê",e:"ok",p:"Recorte por cliente com limites de tamanho. É só esse texto que o modelo lê.",l:["Cache curto","No máximo 8 clientes por consulta","Tetos por campo"]},
 modelo:{k:"Etapa 5",t:"Modelo",e:"ok",p:"Gateway único de modelos: chave por usuário, cadeia paga, limite por usuário. Nenhum modelo gratuito.",l:["JEV é o roteador preferido; até o registro, um modelo pago responde","O dossiê textual sai para o provedor: decisão D1 em aberto"]},
 saida:{k:"Etapa 6",t:"Rascunho e aprovação",e:"ok",p:"Toda saída é rascunho. A pessoa aprova, ajusta ou descarta. A decisão e o motivo voltam como memória do cliente.",l:["Ata, copy, arte, plano de sprint","Patches de peça só em campos permitidos","Desfazer disponível"]},
 dest:{k:"Saídas",t:"Entregas",e:"ok",p:"Entregas do Hub, páginas publicadas, Drive e MCP, Chat.",l:["Só depois da aprovação humana"]},
 dev:{k:"Em desenvolvimento",t:"Subir campanhas direto",e:"dev",p:"O agente prepara, a pessoa aprova, e a ação sai com a credencial individual dela. Nível 'sempre humano'.",l:["Hoje o Hub lê mídia e propõe","Entra depois da tela única"]},
 aud:{k:"Governança",t:"Auditoria",e:"ok",p:"Registro de quem fez o quê, incluindo ações 'via agente'.",l:["Retenção e exclusão: decisão D2 em aberto"]},
 mem:{k:"Aprendizado",t:"Memória do cliente",e:"ok",p:"Cada aprovação ou ajuste vira regra revisável daquele cliente e volta à coleta.",l:["Motivo de reprovação vira 'evitar'","Taxa de aceite só aparece com 5 ou mais decisões"]}};
var N=[["pessoa","Pessoa","time · coordenador · admin","Entrada",0,190,"fonte"],["term","Agente de terminal","token pessoal","Entrada",0,330,"fonte"],
["ident","1 · Identidade","quem pergunta","Etapa 1",215,260,"etapa"],["cart","2 · Carteira","só os clientes dela","Etapa 2",430,260,"etapa"],["cofre","Cofre de conexões","1 secret por pessoa","Individual",430,500,"ind"],
["dados","Banco DADOS","clientes · check-ins · atas","Fonte",645,20,"fonte"],["prod","Banco PROD","rotinas · aprovações · memória","Fonte",645,130,"fonte"],["ekyte","Ekyte","tarefas · executado","Fonte",645,240,"fonte"],["midia","Mídia e Tráfego","metas · campanhas (leitura)","Fonte",645,350,"fonte"],["mcp","Conectores MCP","Drive · Ads · GA4 · CRM","Individual",645,500,"ind"],
["coleta","3 · Coleta","fatos com fonte e data","Etapa 3",860,260,"etapa"],["dossie","4 · Dossiê","o que o modelo lê","Etapa 4",1075,260,"etapa"],["modelo","5 · Modelo","gateway · cadeia paga","Etapa 5",1290,260,"etapa"],
["saida","6 · Rascunho e aprovação","a pessoa decide","Humano",1505,260,"humano"],["dest","Entregas · Pages · Drive · Chat","depois de aprovado","Saída",1720,130,"fonte"],["aud","Auditoria","quem fez o quê","Governança",1720,260,"fonte"],["dev","Subir campanhas","em desenvolvimento","Em desenvolvimento",1720,390,"dev"],["mem","Memória do cliente","a decisão ensina","Aprendizado",1290,520,"etapa"]];
var C=[["pessoa","ident"],["term","ident"],["ident","cart"],["cart","dados"],["cart","prod"],["cart","ekyte"],["cart","midia"],["cart","mcp"],["cofre","mcp"],["dados","coleta"],["prod","coleta"],["ekyte","coleta"],["midia","coleta"],["mcp","coleta"],["coleta","dossie"],["dossie","modelo"],["modelo","saida"],["saida","dest"],["saida","dev"],["saida","aud"],["saida","mem"],["mem","coleta"]];
var ed=null,ids={},byId={};
function initFlow(){if(ed)return;var el=document.getElementById("df");ed=new Drawflow(el);ed.reroute=false;ed.start();ed.editor_mode="fixed";
 N.forEach(function(n){var h='<div class="nd"><i>'+n[3]+'</i><b>'+n[1]+'</b><span>'+n[2]+'</span></div>';var id=ed.addNode(n[0],1,1,n[4],n[5],n[6],{key:n[0]},h);ids[n[0]]=id;byId[id]=n[0];});
 C.forEach(function(c){ed.addConnection(ids[c[0]],ids[c[1]],"output_1","input_1")});
 el.addEventListener("click",function(e){var nd=e.target.closest(".drawflow-node");if(!nd)return;var key=byId[nd.id.replace("node-","")];show(key)});
 fit();}
function fit(){var w=document.getElementById("df").clientWidth||1000,z=Math.max(.35,Math.min(.9,(w-36)/1880));ed.zoom=z;ed.zoom_last_value=z;ed.canvas_x=18;ed.canvas_y=76;ed.precanvas.style.transformOrigin="0 0";ed.precanvas.style.transform="translate(18px,76px) scale("+z+")"}
function show(k){var d=INFO[k];if(!d)return;document.getElementById("pn").innerHTML='<div class="k">'+d.k+'</div><h3>'+d.t+'</h3><p>'+d.p+'</p><ul>'+d.l.map(function(x){return"<li>"+x+"</li>"}).join("")+'</ul><span class="est '+d.e+'">'+({ok:"no ar",dev:"em desenvolvimento",ind:"conexão individual"}[d.e])+'</span>'}
function modo(m){document.body.classList.remove("flow","api");if(m!=="doc")document.body.classList.add(m);document.querySelectorAll("#modo button").forEach(function(b){b.classList.toggle("on",b.dataset.m===m)});
 if(m==="doc"){setTimeout(renderMm,50)}
 if(m==="flow"){initFlow();setTimeout(fit,60)}
 if(m==="api"){var f=document.getElementById("apif");if(!f.getAttribute("src"))f.setAttribute("src","https://marcoslrvusa.github.io/v4perettoco/pia-api-2026/")}
 window.scrollTo(0,0);try{history.replaceState(null,"","#"+({flow:"visual",doc:"documentacao",api:"api"}[m]))}catch(e){}}
document.getElementById("modo").onclick=function(e){var b=e.target.closest("button");if(b)modo(b.dataset.m)};document.getElementById("cta").onclick=function(){modo("flow")};
function zz(d){var z=Math.max(.3,Math.min(1.4,ed.zoom+d));ed.zoom=z;ed.zoom_last_value=z;ed.precanvas.style.transformOrigin="0 0";ed.precanvas.style.transform="translate("+ed.canvas_x+"px,"+ed.canvas_y+"px) scale("+z+")"}document.getElementById("zi").onclick=function(){zz(.1)};document.getElementById("zo").onclick=function(){zz(-.1)};document.getElementById("zf").onclick=function(){fit()};
window.addEventListener("resize",function(){if(ed&&document.body.classList.contains("flow"))fit()});
var hh=location.hash;modo(hh==="#api"?"api":(hh==="#documentacao"||hh==="#doc"||/^#s\d/.test(hh))?"doc":"flow");if(/^#s\d/.test(hh))setTimeout(function(){var e=document.querySelector(hh);if(e)e.scrollIntoView()},300);
</script></body></html>'''
open('index.html','w').write(PAGE);print(len(PAGE))
