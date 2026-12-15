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
.seg2{display:inline-flex;align-items:center;gap:2px;background:#fff;border:1px solid var(--line);border-radius:999px;padding:3px}
.seg2 button{border:0;background:transparent;font:600 12px 'IBM Plex Sans';color:var(--ink2);padding:6px 11px;border-radius:999px;cursor:pointer;width:auto;height:auto;display:inline-flex;align-items:center;gap:6px}
.seg2 button.on{background:var(--ink);color:#fff}.seg2 button i{width:9px;height:9px;border-radius:3px;display:inline-block}.seg2 span{font:600 12px 'IBM Plex Sans';color:var(--ink2);padding:0 8px;min-width:104px;text-align:center}
.fct{right:16px}
.hint{position:absolute;left:16px;bottom:16px;z-index:5;background:#fff;border:1px solid var(--line);border-radius:var(--r);padding:14px 18px;font-size:14px;color:var(--ink2);max-width:520px;box-shadow:0 6px 20px rgba(0,0,0,.07)}
body.flow .pn.on~.x{display:none}
.pn{display:none}.pn.on{display:block}.pn.on ~ .hint,.fv:has(.pn.on) .hint{display:none}
.pn{width:min(1040px,calc(100% - 32px));max-height:46%}
.pn .cls{position:absolute;right:14px;top:10px;border:0;background:var(--bg);border-radius:99px;width:30px;height:30px;font-size:18px;cursor:pointer}
.pn .ph{display:flex;justify-content:space-between;align-items:flex-start;gap:12px;padding-right:34px}
.pn .um{font:600 16px/1.45 'IBM Plex Sans';color:var(--ink);margin:2px 0 12px}
.pn .cols{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}
.pn h6{font:700 10.5px 'IBM Plex Sans';letter-spacing:.1em;text-transform:uppercase;color:var(--gold-d);margin:0 0 6px}
.pn ul{padding-left:16px;margin:0}.pn li{font-size:13px;margin:3px 0;line-height:1.4}
.pn .nb{display:flex;gap:28px;margin-top:14px;padding-top:12px;border-top:1px dashed var(--line);flex-wrap:wrap}
.chp{border:1px solid var(--line);background:#fff;border-radius:999px;padding:4px 11px;font:600 12px 'IBM Plex Sans';color:var(--ink);cursor:pointer;margin:0 6px 6px 0}.chp:hover{border-color:var(--gold);color:var(--gold-d)}.nil{font-size:12px;color:var(--mute)}
.drawflow .drawflow-node.dim{opacity:.18}
#df.focus .drawflow-node:not(.sel):not(.rel){opacity:.28}
#df.focus .connection .main-path{stroke:#d9d9d9}#df.focus .connection.hl .main-path{stroke:var(--gold);stroke-width:3px}
.drawflow .drawflow-node.sel{border-color:var(--gold);box-shadow:0 0 0 3px rgba(229,9,20,.18),0 10px 24px rgba(229,9,20,.2)}
.drawflow .drawflow-node.rel{border-color:#f0a0a4}
.drawflow .drawflow-node{transition:opacity .2s,box-shadow .2s,border-color .2s}
.rot2{flex-wrap:wrap}.rot2 b{font:700 11px 'IBM Plex Sans';letter-spacing:.08em;text-transform:uppercase;color:var(--gold-d);padding:0 8px}
.rot{background:var(--gold-ll);border:1px solid var(--gold-l);border-radius:10px;padding:10px 14px;margin:0 0 12px;font-size:14px;color:var(--ink)}.rot h6{margin:0 0 4px}
.tec{font:700 10.5px 'IBM Plex Sans';letter-spacing:.1em;text-transform:uppercase;color:var(--mute);margin:2px 0 8px;display:flex;align-items:center;gap:10px}.tec:after{content:"";flex:1;height:1px;background:var(--line)}
.bdg{position:absolute;left:-10px;top:-10px;width:24px;height:24px;border-radius:50%;background:var(--gold);color:#fff;font:700 12px 'IBM Plex Sans';display:grid;place-items:center;box-shadow:0 2px 8px rgba(229,9,20,.4);z-index:3}
#df.jrn .drawflow-node:not(.jon){opacity:.2}#df.jrn .drawflow-node.jon{border-color:var(--gold)}
.jst{padding-left:20px;margin:6px 0 0;column-count:2;column-gap:28px}.jst li{font-size:13.5px;margin:0 0 9px;break-inside:avoid;color:var(--ink2)}
@media(max-width:900px){.pn .cols{grid-template-columns:1fr}}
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
<div class="seg2"><button id="pv" title="Anterior (←)">◀</button><span id="stepl">clique em uma caixa</span><button id="nx" title="Próximo (→)">▶</button></div><div class="seg2 rot2" id="rotl"><b>Rotina de uso:</b><button data-j="checkin">Preparar check-in</button><button data-j="ata">Montar a ata</button><button data-j="peca">Criar uma peça</button><button data-j="coord">Acompanhar a carteira</button><button data-j="term">Pedir pelo terminal</button><button data-j="trafego">Revisar tráfego</button></div><div class="seg2" id="fil"><button class="on" data-f="all">Tudo</button><button data-f="etapa"><i style="background:#E50914"></i>Etapas</button><button data-f="fonte"><i style="background:#cfcfcf"></i>Fontes</button><button data-f="humano"><i style="background:#1E2124"></i>Humano decide</button><button data-f="ind"><i style="background:#0E8420"></i>Individual</button><button data-f="dev"><i style="background:#FBF1E3;border:1px dashed #B26A00"></i>Em desenvolvimento</button></div></div><div id="df"></div></div>
<div class="hint" id="hint">Leia da esquerda para a direita. <b>Clique em qualquer caixa</b> para ver o que contém, o que faz e quais regras valem. Use <b>◀ ▶</b> (ou as setas do teclado) para percorrer o fluxo.</div><aside class="pn" id="pn"></aside></div></div>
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
 pessoa:{k:"Camada de entrada",t:"Pessoa",e:"ok",um:"Quem usa o Hub: time, coordenação e admin, pelo navegador.",
  contem:["Home em grade e Minha Função","Decisões e fila única do coordenador","Atas, Agentes, Estúdio, Tráfego","Chat com a Sofia e terminal no navegador"],
  cap:["Ver só a própria carteira","Aprovar, ajustar ou descartar saídas de agente","Conversar com o Hub em linguagem natural","Admin usa 'Ver como' para exceções"],
  reg:["Entra por sessão autenticada","Nenhuma tela mostra cliente fora da carteira"]},
 term:{k:"Camada de entrada",t:"Agente de terminal",e:"ok",um:"Claude Code, OpenCode, Gemini CLI e Cursor falam com o Hub por MCP ou API.",
  contem:["Servidor MCP com 16 ferramentas","API REST v1 com 17 operações","4 prompts prontos e 6 recursos","Gestão de tokens pessoais"],
  cap:["Ler clientes, check-ins, risco, rituais e dossiê","Montar e criar rascunho de ata","Ler e guardar notas no Acervo"],
  reg:["Token pessoal; só o hash fica guardado","Até 10 tokens ativos por pessoa; validade de até 365 dias","120 chamadas por minuto por token","Escreve só rascunho; nada é publicado sozinho"]},
 ident:{k:"Etapa 1 · Identidade",t:"Identidade",e:"ok",um:"Descobre quem está perguntando antes de qualquer dado ser lido.",
  contem:["Gateway de entrada com autenticação por sessão","Serviço de login: cadastro com aprovação e redefinição de senha","Tokens pessoais para agentes","Registro de auditoria"],
  cap:["Identificar pessoa ou agente em toda chamada","Recusar chamada sem identidade (401)","Marcar o que veio 'via agente'"],
  reg:["Sem identidade, nada é lido","Senhas guardadas só como hash","Rotas de integração validam token próprio"]},
 cart:{k:"Etapa 2 · Carteira",t:"Carteira",e:"ok",um:"Define quais clientes a pessoa pode ver. Tudo abaixo herda esse recorte.",
  contem:["Clientes atribuídos à pessoa","Serviços em que ela atua","Catálogo canônico de clientes","Regras de fase (churn e encerrados ficam fora)"],
  cap:["Filtrar toda fonte, inclusive para agentes","Reconhecer apelidos de cliente sem confundir com outro cliente","Mostrar só o que a pessoa acompanha"],
  reg:["Nega por padrão","Falha ao resolver = lista vazia, nunca 'todos'","Admin também só vê a própria carteira","Cache curto do escopo"]},
 cofre:{k:"Conexões individuais",t:"Cofre de conexões",e:"ind",um:"Cada pessoa liga as próprias ferramentas com o próprio secret.",
  contem:["Conexões MCP por usuário","Secret gerado no painel de API de cada ferramenta","Pré-configuração pela tecnologia para acessos compartilhados e seguros"],
  cap:["Usar a ferramenta com a permissão da própria pessoa","Revogar uma conexão sem afetar as outras","Rastrear quem usou o quê"],
  reg:["Isolado entre usuários: MCP de outra pessoa é bloqueado no turno do agente","Proteção em repouso e rotação do secret: decisão D3 em aberto"]},
 dados:{k:"Fonte de dados",t:"Banco DADOS",e:"ok",um:"O banco da operação: o que a V4 já sabe sobre clientes e serviços.",
  contem:["Catálogo de clientes e serviços","Check-ins (ROPRE) e combinados","Atas e rituais","Auditoria","Memória do assistente (RAG)"],
  cap:["Alimentar dossiê, atas e Sentinela","Guardar rascunhos de ata com selo 'via agente'","Registrar auditoria das ações"],
  reg:["A origem do dado é a operação V4; o Hub não é dono dela","Erro de leitura aparece como erro, não como 'sem dados'","Retenção: decisão D2 em aberto"]},
 prod:{k:"Fonte de dados",t:"Banco PROD",e:"ok",um:"O banco de execução e memória: o que o Hub e os agentes geram.",
  contem:["Rotinas e execuções","Aprovações pendentes","Templates de rotina","Memória vetorial dos agentes"],
  cap:["Alimentar a fila única do coordenador","Guardar a memória por cliente","Medir desempenho dos agentes (taxa de aceite, tempo até decidir)"],
  reg:["Aprovação com mais de 7 dias é arquivada","Taxa de aceite só aparece com 5 ou mais decisões"]},
 ekyte:{k:"Fonte de dados",t:"Ekyte",e:"ok",um:"O que foi combinado e o que foi executado: tarefas e workspaces.",
  contem:["Tarefas e status por workspace","Vínculo cliente × workspace (manual quando preciso)"],
  cap:["Mostrar o 'executado' no dossiê","Apontar cliente sem tarefa","Cruzar combinado × executado"],
  reg:["Só leitura: agente nunca cria nem altera tarefa","Token por workspace","'Combinado sem tarefa' = 'sem evidência', nunca 'não foi feito'"]},
 midia:{k:"Fonte de dados",t:"Mídia e Tráfego",e:"ok",um:"Performance de campanhas, metas e orçamentos, em leitura.",
  contem:["Clientes, contas de anúncio e metas","Orçamentos e limites mensais","Meta Ads e Google Ads (desempenho)","Painel de Tráfego automatizado"],
  cap:["Apontar exceções e riscos","Alimentar o copiloto de Tráfego","Preparar leitura para check-in"],
  reg:["Somente leitura hoje","Subir ou alterar campanha: em desenvolvimento, sempre com aprovação"]},
 mcp:{k:"Fonte de dados · conexão individual",t:"Conectores MCP",e:"ind",um:"Qualquer servidor MCP de rede, com a credencial da própria pessoa.",
  contem:["Cliente MCP (HTTP e HTTP+SSE)","Ekyte e envio de resumo ao Chat (em uso)","Google Drive, GA4, Search Console, HubSpot, Kommo, Shopify, Tray (previstos)"],
  cap:["Listar e chamar ferramentas do servidor","Adicionar um conector novo sem mexer no núcleo"],
  reg:["Só servidores de rede; sem executar comando local","Bloqueio de endereços internos (anti-SSRF)","Resposta até 4 MB e tempo limite de 60 s","Os 'previstos' ainda não estão ligados"]},
 coleta:{k:"Etapa 3 · Coleta",t:"Coleta",e:"ok",um:"Reúne os fatos de cada fonte, cada um com fonte e data.",
  contem:["Coletores de check-in, combinados, tarefas, tráfego e acervo","Memória do cliente (decisões anteriores)","Cache de 10 minutos"],
  cap:["Cruzar fontes de uma vez","Reaproveitar o que já foi decidido para aquele cliente"],
  reg:["Número vem do banco ou do Ekyte, nunca da IA","Erro de fonte aparece como erro","Máximo de 8 clientes por consulta"]},
 dossie:{k:"Etapa 4 · Dossiê",t:"Dossiê",e:"ok",um:"O recorte final por cliente. É só isso que o modelo lê.",
  contem:["Fatos com fonte e data","Cruzamento 'combinado × executado × atenção'","Tetos de tamanho por campo"],
  cap:["Municiar a ata item a item (a pessoa escolhe o que inserir)","Servir agentes de terminal pelo MCP e pela API"],
  reg:["Texto longo é cortado só nos tetos definidos, nunca em silêncio","Acesso igual ao da carteira"]},
 modelo:{k:"Etapa 5 · Modelo",t:"Modelo",e:"ok",um:"O gateway de modelos de IA, com chave por pessoa e cadeia paga.",
  contem:["Gateway único (LiteLLM) com chave por usuário","JEV, o roteador preferido","Leitura de imagem e geração de fundo de imagem","Busca na web"],
  cap:["Escolher o modelo pela cadeia e cair para o próximo se falhar","Medir custo por pessoa","Gerar texto, ler imagem e criar fundos"],
  reg:["Nenhum modelo gratuito em nenhum ponto do Hub","20 requisições por minuto por pessoa; 10 imagens a cada 10 minutos","O dossiê textual sai para o provedor: decisão D1 em aberto"]},
 saida:{k:"Etapa 6 · Saída",t:"Rascunho e aprovação",e:"ok",um:"Toda saída é rascunho. A pessoa decide; a decisão vira aprendizado.",
  contem:["Atas (direcionada e Working Backwards)","Copy e arte no Estúdio em conversa","Plano de sprint a partir do planning","Livro de FCAs: registro imutável e compartilhado","Fila única do coordenador"],
  cap:["Aprovar, ajustar ou descartar em um clique","Desfazer uma rodada do agente","Compartilhar com o coordenador com status ciente, ajustes ou aprovado","Validar a peça por regras fixas antes de mostrar"],
  reg:["Patches de peça só em campos permitidos","Texto e logo saem do nosso renderizador, não da IA","Ajustes exigem comentário; o autor não aprova a si mesmo"]},
 dest:{k:"Saída",t:"Entregas",e:"ok",um:"O que sai do Hub depois de aprovado.",
  contem:["Entregas do Hub (HTML, PDF e outros formatos)","Peretto Pages: páginas publicadas","Envio por MCP e Drive","Resumo diário no Google Chat"],
  cap:["Baixar e compartilhar entregas","Publicar página com endereço próprio","Avisar a pessoa certa na fila única"],
  reg:["Só depois da aprovação humana","Acesso por carteira também nas entregas"]},
 aud:{k:"Governança",t:"Auditoria",e:"ok",um:"Registra quem fez o quê, inclusive o que veio de agente.",
  contem:["Registro de ações sensíveis","Selo 'via agente' nas atas","Desempenho dos agentes"],
  cap:["Responder 'quem alterou e quando'","Sustentar due diligence e revisão de acessos"],
  reg:["Prazo de guarda e exclusão: decisão D2 em aberto"]},
 dev:{k:"Em desenvolvimento",t:"Subir campanhas direto",e:"dev",um:"O agente prepara, a pessoa aprova e a ação sai com a credencial dela.",
  contem:["Módulo de integração com Meta Ads e Google Ads","Fluxo de aprovação para ações que gastam verba"],
  cap:["Criar e ajustar campanha nas plataformas (previsto)","Registrar quem aprovou cada ação"],
  reg:["Nível 'sempre humano'","Credencial individual (decisão D4 em aberto)","Ainda não está no ar"]},
 mem:{k:"Aprendizado",t:"Memória do cliente",e:"ok",um:"Cada aprovação ou ajuste ensina o Hub sobre aquele cliente.",
  contem:["Decisões gravadas por cliente","Motivos de reprovação ('evitar')","Sentinela da carteira: risco com fonte e data","Ficha de cada agente (autonomia, aceite)"],
  cap:["Evitar repetir o erro já recusado","Voltar as lições ao próximo dossiê","Apontar quem pede atenção na carteira"],
  reg:["Lições são revisáveis","Taxa de aceite só com 5 ou mais decisões"]}};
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
 el.addEventListener("click",function(e){var nd=e.target.closest(".drawflow-node");if(!nd)return;show(byId[nd.id.replace("node-","")])});document.getElementById("pn").addEventListener("click",function(e){var b=e.target.closest(".chp");if(b)show(b.dataset.k)});document.addEventListener("keydown",function(e){if(!document.body.classList.contains("flow"))return;if(e.key==="ArrowRight"||e.key==="ArrowDown"){e.preventDefault();go(1)}if(e.key==="ArrowLeft"||e.key==="ArrowUp"){e.preventDefault();go(-1)}if(e.key==="Escape")clear()});document.getElementById("nx").onclick=function(){go(1)};document.getElementById("pv").onclick=function(){go(-1)};document.getElementById("rotl").onclick=function(e){var b=e.target.closest("button");if(b)jshow(b.dataset.j)};document.getElementById("fil").onclick=function(e){var b=e.target.closest("button");if(b)filt(b.dataset.f)};
 fit();}
function fit(){var w=document.getElementById("df").clientWidth||1000;var h=document.getElementById("df").clientHeight||700;var z=Math.max(.35,Math.min(.9,(w-36)/1880,(h-440)/600));ed.zoom=z;ed.zoom_last_value=z;ed.canvas_x=18;ed.canvas_y=108;ed.precanvas.style.transformOrigin="0 0";ed.precanvas.style.transform="translate(18px,108px) scale("+z+")"}
var PR={pessoa:"Você abre o Hub, vê na Home o que precisa de decisão hoje e conversa com a Sofia quando quer algo.",term:"Quem trabalha no terminal pede 'monte a ata do Working Backwards desta semana' e o agente usa o Hub como fonte.",ident:"Você só faz login. O resto é automático: o Hub sabe quem você é em cada clique.",cart:"Você só enxerga os seus clientes. Se um cliente não aparece, o ajuste é na carteira, não na tela.",cofre:"Na primeira vez que usa uma ferramenta (por exemplo o Drive), você cadastra o seu secret. Ele fica só seu.",dados:"É de onde vêm check-ins passados, combinados e atas. Ninguém precisa copiar e colar de outro lugar.",prod:"É onde ficam as aprovações pendentes e o que cada agente já fez. Alimenta a fila do coordenador.",ekyte:"Mostra o que o time de fato executou. Sem tarefa, o Hub diz 'sem evidência', não 'não fez'.",midia:"Alimenta o painel de Tráfego e a leitura de performance que entra no check-in.",mcp:"Liga o Hub às suas ferramentas (Drive, mídia, CRM). Cada pessoa liga as suas.",coleta:"Acontece sozinha quando você pede um dossiê ou uma ata. Você só escolhe o cliente e o período.",dossie:"É a tela 'Municiar a ata': três colunas (combinado, executado, atenção) onde você marca item a item.",modelo:"A IA escreve, cruza e resume. Você nunca fala com o provedor: o Hub escolhe o modelo.",saida:"Tudo que a IA entrega chega como rascunho. Você aprova, ajusta ou descarta, e pode desfazer.",dest:"Depois de aprovar, a entrega vai para o portal, vira página publicada ou segue para Drive e Chat.",aud:"Fica registrado quem aprovou o quê. Serve para revisão de acessos e auditoria.",dev:"Hoje o Hub propõe e você sobe a campanha no gerenciador. No futuro, sobe direto, com a sua aprovação.",mem:"Quando você recusa e explica o motivo, o Hub lembra e não repete aquilo naquele cliente."};
var J=[
{id:"checkin",t:"Preparar o check-in",q:"Account · antes da reunião com o cliente",st:[["ident","Entra no Hub; a sessão identifica você."],["cart","O Hub abre só os clientes da sua carteira."],["dados","Puxa check-ins anteriores e combinados."],["ekyte","Traz o que o time executou desde a última reunião."],["midia","Traz a performance do período."],["coleta","Reúne tudo com fonte e data."],["dossie","Monta o dossiê do cliente."],["modelo","A IA cruza combinado × executado e aponta atenção."],["saida","Você revisa o rascunho e leva para a reunião."],["mem","O que foi decidido vira memória do cliente."]]},
{id:"ata",t:"Montar a ata",q:"Account ou coordenador · depois da reunião",st:[["ident","Entra no Hub."],["cart","Escolhe um cliente da sua carteira."],["dossie","Abre 'Municiar a ata': combinado, executado e atenção."],["modelo","A IA sugere o texto a partir dos fatos."],["saida","Você escolhe item a item o que entra e salva o rascunho."],["aud","A criação fica registrada (e marcada se veio de agente)."],["mem","Seus ajustes ensinam o Hub sobre aquele cliente."]]},
{id:"peca",t:"Criar uma peça",q:"Design ou qualquer pessoa · Estúdio em conversa",st:[["ident","Entra no Hub."],["cart","Escolhe o cliente; o Hub carrega a marca dele."],["mcp","O agente pesquisa referências na web."],["modelo","Gera o fundo e escreve o texto."],["saida","Texto e logo saem do nosso renderizador; você ajusta ou desfaz."],["dest","Salva em Entregas ou publica como página."],["mem","A escolha vira preferência daquele cliente."]]},
{id:"coord",t:"Acompanhar a carteira",q:"Coordenador · rotina diária",st:[["ident","Entra no Hub."],["cart","Vê a carteira do squad, não a empresa inteira."],["prod","A fila única junta aprovações, atas e entregas pendentes."],["mem","O Sentinela aponta quem pede atenção, com fonte e data."],["saida","Decide em um clique: aprovar, ajustar ou adiar."],["aud","Cada decisão fica registrada."]]},
{id:"term",t:"Pedir pelo terminal",q:"Quem usa Claude Code ou Cursor",st:[["term","Pede 'monte a ata desta semana' ao agente."],["ident","O token pessoal identifica quem pede."],["cart","Só clientes dessa pessoa."],["dossie","O agente lê o dossiê pelo MCP."],["saida","Cria um rascunho de ata, nunca publica."],["aud","Fica marcado 'via agente'."]]},
{id:"trafego",t:"Revisar o tráfego",q:"Gestor de tráfego · semanal",st:[["ident","Entra no Hub."],["cart","Vê as contas dos seus clientes."],["midia","Lê performance, metas e orçamento."],["coleta","Reúne e compara."],["modelo","A IA aponta exceções e riscos."],["saida","Você decide o ajuste."],["dev","No futuro, a subida sai direto, com a sua aprovação."]]}];
var curJ=null;
var ORDER=["pessoa","term","ident","cart","dados","prod","ekyte","midia","mcp","cofre","coleta","dossie","modelo","saida","dest","aud","dev","mem"],curK=null;
function nm(k){return INFO[k].t}
function chips(list,empty){return list.length?list.map(function(x){return '<button class="chp" data-k="'+x+'">'+nm(x)+'</button>'}).join(""):'<span class="nil">'+empty+'</span>'}
function col(t,l){return '<div><h6>'+t+'</h6><ul>'+l.map(function(x){return"<li>"+x+"</li>"}).join("")+'</ul></div>'}
function show(k){var d=INFO[k];if(!d)return;if(curJ){var keep=curJ;}curK=k;
 var from=C.filter(function(c){return c[1]===k}).map(function(c){return c[0]}),to=C.filter(function(c){return c[0]===k}).map(function(c){return c[1]});
 document.getElementById("pn").innerHTML='<button class="cls" id="pcls" aria-label="Fechar">×</button><div class="ph"><div><div class="k">'+d.k+'</div><h3>'+d.t+'</h3></div><span class="est '+d.e+'">'+({ok:"no ar",dev:"em desenvolvimento",ind:"conexão individual"}[d.e])+'</span></div><p class="um">'+d.um+'</p><div class="rot"><h6>Na rotina</h6>'+(PR[k]||"")+'</div><div class="tec">Por baixo do capô</div><div class="cols">'+col("O que contém",d.contem)+col("O que faz",d.cap)+col("Regras e limites",d.reg)+'</div><div class="nb"><div><h6>Recebe de</h6>'+chips(from,'início do fluxo')+'</div><div><h6>Entrega a</h6>'+chips(to,'fim do fluxo')+'</div></div>';
 document.getElementById("pn").classList.add("on");
 document.querySelectorAll(".drawflow-node").forEach(function(n){n.classList.remove("sel","rel")});
 var id=ids[k],nd=document.getElementById("node-"+id);if(nd)nd.classList.add("sel");
 var rel={};from.concat(to).forEach(function(x){rel[x]=1});
 Object.keys(rel).forEach(function(x){var e=document.getElementById("node-"+ids[x]);if(e)e.classList.add("rel")});
 document.getElementById("df").classList.add("focus");
 document.querySelectorAll("#df .connection").forEach(function(c){var on=c.classList.contains("node_in_node-"+id)||c.classList.contains("node_out_node-"+id);c.classList.toggle("hl",on)});
 document.getElementById("pcls").onclick=clear;
 var ix=ORDER.indexOf(k);document.getElementById("stepl").textContent=(ix+1)+" de "+ORDER.length}
function clear(){curK=null;if(curJ){curJ=null;document.querySelectorAll(".bdg").forEach(function(b){b.remove()});document.querySelectorAll(".drawflow-node").forEach(function(n){n.classList.remove("jon")});document.getElementById("df").classList.remove("jrn");document.querySelectorAll("#rotl button").forEach(function(b){b.classList.remove("on")})}document.getElementById("pn").classList.remove("on");document.getElementById("df").classList.remove("focus");document.querySelectorAll(".drawflow-node").forEach(function(n){n.classList.remove("sel","rel")});document.querySelectorAll("#df .connection").forEach(function(c){c.classList.remove("hl")});document.getElementById("stepl").textContent="clique em uma caixa"}
function jclear(){curJ=null;document.querySelectorAll(".bdg").forEach(function(b){b.remove()});document.querySelectorAll(".drawflow-node").forEach(function(n){n.classList.remove("jon")});document.getElementById("df").classList.remove("jrn");document.querySelectorAll("#rotl button").forEach(function(b){b.classList.remove("on")})}
function jshow(id){clear();jclear();var j=J.filter(function(x){return x.id===id})[0];if(!j)return;curJ=id;
 document.getElementById("df").classList.add("jrn");
 j.st.forEach(function(p,i){var n=document.getElementById("node-"+ids[p[0]]);if(!n)return;n.classList.add("jon");var b=document.createElement("span");b.className="bdg";b.textContent=i+1;n.appendChild(b)});
 document.querySelectorAll("#rotl button").forEach(function(b){b.classList.toggle("on",b.dataset.j===id)});
 var pn=document.getElementById("pn");pn.innerHTML='<button class="cls" id="pcls" aria-label="Fechar">×</button><div class="ph"><div><div class="k">Rotina de uso · '+j.q+'</div><h3>'+j.t+'</h3></div></div><p class="um">Siga os números no desenho. Clique num passo para ver o que existe por baixo.</p><ol class="jst">'+j.st.map(function(p){return '<li><button class="chp" data-k="'+p[0]+'">'+nm(p[0])+'</button> '+p[1]+'</li>'}).join("")+'</ol>';
 pn.classList.add("on");document.getElementById("pcls").onclick=function(){jclear();clear()};document.getElementById("stepl").textContent="rotina: "+j.t}
function go(d){var i=curK?ORDER.indexOf(curK):-1;i=(i+d+ORDER.length)%ORDER.length;show(ORDER[i])}
function filt(f){document.querySelectorAll("#df .drawflow-node").forEach(function(n){var k=byId[n.id.replace("node-","")],cl=n.className,ok=f==="all"||(f==="etapa"&&cl.indexOf("etapa")>-1)||(f==="fonte"&&cl.indexOf("fonte")>-1)||(f==="humano"&&cl.indexOf("humano")>-1)||(f==="ind"&&cl.indexOf("ind")>-1)||(f==="dev"&&cl.indexOf("dev")>-1);n.classList.toggle("dim",!ok)});document.querySelectorAll("#fil button").forEach(function(b){b.classList.toggle("on",b.dataset.f===f)})}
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
