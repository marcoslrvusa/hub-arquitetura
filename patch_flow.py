s=open('build_premium.py').read()
i=s.index('var INFO={'); j=s.index('var N=[[')
INFO='''var INFO={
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
'''
s=s[:i]+INFO+s[j:]
# show() novo + interatividade
a=s.index('function show(k)'); b=s.index('function modo(m)')
SHOW='''var ORDER=["pessoa","term","ident","cart","dados","prod","ekyte","midia","mcp","cofre","coleta","dossie","modelo","saida","dest","aud","dev","mem"],curK=null;
function nm(k){return INFO[k].t}
function chips(list){return list.length?list.map(function(x){return '<button class="chp" data-k="'+x+'">'+nm(x)+'</button>'}).join(""):'<span class="nil">início do fluxo</span>'}
function col(t,l){return '<div><h6>'+t+'</h6><ul>'+l.map(function(x){return"<li>"+x+"</li>"}).join("")+'</ul></div>'}
function show(k){var d=INFO[k];if(!d)return;curK=k;
 var from=C.filter(function(c){return c[1]===k}).map(function(c){return c[0]}),to=C.filter(function(c){return c[0]===k}).map(function(c){return c[1]});
 document.getElementById("pn").innerHTML='<button class="cls" id="pcls" aria-label="Fechar">×</button><div class="ph"><div><div class="k">'+d.k+'</div><h3>'+d.t+'</h3></div><span class="est '+d.e+'">'+({ok:"no ar",dev:"em desenvolvimento",ind:"conexão individual"}[d.e])+'</span></div><p class="um">'+d.um+'</p><div class="cols">'+col("O que contém",d.contem)+col("O que faz",d.cap)+col("Regras e limites",d.reg)+'</div><div class="nb"><div><h6>Recebe de</h6>'+chips(from)+'</div><div><h6>Entrega a</h6>'+chips(to)+'</div></div>';
 document.getElementById("pn").classList.add("on");
 document.querySelectorAll(".drawflow-node").forEach(function(n){n.classList.remove("sel","rel")});
 var id=ids[k],nd=document.getElementById("node-"+id);if(nd)nd.classList.add("sel");
 var rel={};from.concat(to).forEach(function(x){rel[x]=1});
 Object.keys(rel).forEach(function(x){var e=document.getElementById("node-"+ids[x]);if(e)e.classList.add("rel")});
 document.getElementById("df").classList.add("focus");
 document.querySelectorAll("#df .connection").forEach(function(c){var on=c.classList.contains("node_in_node-"+id)||c.classList.contains("node_out_node-"+id);c.classList.toggle("hl",on)});
 document.getElementById("pcls").onclick=clear;
 var ix=ORDER.indexOf(k);document.getElementById("stepl").textContent=(ix+1)+" de "+ORDER.length}
function clear(){curK=null;document.getElementById("pn").classList.remove("on");document.getElementById("df").classList.remove("focus");document.querySelectorAll(".drawflow-node").forEach(function(n){n.classList.remove("sel","rel")});document.querySelectorAll("#df .connection").forEach(function(c){c.classList.remove("hl")});document.getElementById("stepl").textContent="clique em uma caixa"}
function go(d){var i=curK?ORDER.indexOf(curK):-1;i=(i+d+ORDER.length)%ORDER.length;show(ORDER[i])}
function filt(f){document.querySelectorAll("#df .drawflow-node").forEach(function(n){var k=byId[n.id.replace("node-","")],cl=n.className,ok=f==="all"||(f==="etapa"&&cl.indexOf("etapa")>-1)||(f==="fonte"&&cl.indexOf("fonte")>-1)||(f==="humano"&&cl.indexOf("humano")>-1)||(f==="ind"&&cl.indexOf("ind")>-1)||(f==="dev"&&cl.indexOf("dev")>-1);n.classList.toggle("dim",!ok)});document.querySelectorAll("#fil button").forEach(function(b){b.classList.toggle("on",b.dataset.f===f)})}
'''
s=s[:a]+SHOW+s[b:]
# fit por altura
s=s.replace('z=Math.max(.35,Math.min(.9,(w-36)/1880))','var h=document.getElementById("df").clientHeight||700;var z=Math.max(.35,Math.min(.9,(w-36)/1880,(h-330)/640))')
# cliques: chips + teclado + clique no vazio
s=s.replace('el.addEventListener("click",function(e){var nd=e.target.closest(".drawflow-node");if(!nd)return;var key=byId[nd.id.replace("node-","")];show(key)});','el.addEventListener("click",function(e){var nd=e.target.closest(".drawflow-node");if(!nd)return;show(byId[nd.id.replace("node-","")])});document.getElementById("pn").addEventListener("click",function(e){var b=e.target.closest(".chp");if(b)show(b.dataset.k)});document.addEventListener("keydown",function(e){if(!document.body.classList.contains("flow"))return;if(e.key==="ArrowRight"||e.key==="ArrowDown"){e.preventDefault();go(1)}if(e.key==="ArrowLeft"||e.key==="ArrowUp"){e.preventDefault();go(-1)}if(e.key==="Escape")clear()});document.getElementById("nx").onclick=function(){go(1)};document.getElementById("pv").onclick=function(){go(-1)};document.getElementById("fil").onclick=function(e){var b=e.target.closest("button");if(b)filt(b.dataset.f)};')
# barra de ferramentas
s=s.replace('<div class="leg"><span><i style="background:#E50914"></i>etapa do contexto</span><span><i style="background:#cfcfcf"></i>fonte de dados</span><span><i style="background:#1E2124"></i>humano decide</span><span><i style="background:#0E8420"></i>conexão individual</span><span><i style="background:#FBF1E3;border:1px dashed #B26A00"></i>em desenvolvimento</span></div></div>',
 '<div class="seg2"><button id="pv" title="Anterior (←)">◀</button><span id="stepl">clique em uma caixa</span><button id="nx" title="Próximo (→)">▶</button></div><div class="seg2" id="fil"><button class="on" data-f="all">Tudo</button><button data-f="etapa"><i style="background:#E50914"></i>Etapas</button><button data-f="fonte"><i style="background:#cfcfcf"></i>Fontes</button><button data-f="humano"><i style="background:#1E2124"></i>Humano decide</button><button data-f="ind"><i style="background:#0E8420"></i>Individual</button><button data-f="dev"><i style="background:#FBF1E3;border:1px dashed #B26A00"></i>Em desenvolvimento</button></div></div>')
# painel inicial
s=s.replace('<aside class="pn" id="pn"><div class="k">Framework</div><h3>Clique em uma caixa</h3><p>Leia da esquerda para a direita: quem pergunta, quais clientes são dela, de onde vêm os fatos, o que o modelo recebe e quem decide o que sai. A linha de volta mostra a aprovação virando memória do cliente.</p></aside>',
 '<div class="hint" id="hint">Leia da esquerda para a direita. <b>Clique em qualquer caixa</b> para ver o que contém, o que faz e quais regras valem. Use <b>◀ ▶</b> (ou as setas do teclado) para percorrer o fluxo.</div><aside class="pn" id="pn"></aside>')
# CSS
css='''.seg2{display:inline-flex;align-items:center;gap:2px;background:#fff;border:1px solid var(--line);border-radius:999px;padding:3px}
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
@media(max-width:900px){.pn .cols{grid-template-columns:1fr}}
'''
s=s.replace('@media(max-width:900px){.pn{position:static',css+'@media(max-width:900px){.pn{position:static',1)
open('build_premium.py','w').write(s)
