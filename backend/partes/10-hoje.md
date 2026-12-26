@sec mapa | Mapa do sistema | Como está hoje | O mapa do sistema | Quem fala com quem, e por onde o dado passa.
<figure><svg viewBox="0 0 1040 600" role="img" aria-label="Mapa: a pessoa entra pelo gateway, que confere o login e entrega ao HubIA. O HubIA fala com o LiteLLM, com os bancos MEMORIA e DADOS, com o disco, com a Oficina, com o n8n e com conectores."><defs><marker id="seta" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#6B7176"/></marker></defs>
<g fill="none" stroke="#6B7176" stroke-width="1.5" marker-end="url(#seta)"><path d="M190 65H246"/><path d="M450 55H506"/><path d="M350 95V146"/><path d="M700 195H776"/><path d="M700 275H776"/><path d="M700 345H736V365H776"/><path d="M330 400V456"/><path d="M620 400V456" stroke-dasharray="6 5"/><path d="M240 335H196"/><path d="M880 510V406"/><path d="M700 385H722V520H776"/></g>
<g fill="#fff" stroke="#1E2124" stroke-width="1.4"><rect x="30" y="35" width="160" height="60" rx="8"/><rect x="250" y="35" width="200" height="60" rx="8"/><rect x="510" y="35" width="190" height="60" rx="8"/><rect x="780" y="160" width="230" height="66" rx="8"/><rect x="780" y="244" width="230" height="66" rx="8"/><rect x="780" y="336" width="230" height="66" rx="8"/><rect x="780" y="514" width="230" height="60" rx="8"/><rect x="240" y="460" width="190" height="66" rx="8"/><rect x="520" y="460" width="190" height="66" rx="8" stroke-dasharray="6 5"/><rect x="30" y="300" width="166" height="72" rx="8"/></g>
<rect x="240" y="150" width="460" height="250" rx="10" fill="#FDECEC" stroke="#E50914" stroke-width="1.8"/>
<g fill="#fff" stroke="#E8B9BC"><rect x="262" y="204" width="200" height="76" rx="6"/><rect x="478" y="204" width="200" height="76" rx="6"/><rect x="262" y="300" width="200" height="76" rx="6"/><rect x="478" y="300" width="200" height="76" rx="6"/></g>
<g fill="#1E2124" font-size="15.5" font-weight="600"><text x="50" y="61">Pessoa</text><text x="268" y="61">Gateway (nginx)</text><text x="528" y="61">Serviço de login</text><text x="262" y="184" font-size="17">HubIA: um processo Node</text><text x="276" y="232">Front novo</text><text x="492" y="232">Conversa com IA</text><text x="276" y="328">Fluxos</text><text x="492" y="328">API e MCP</text><text x="798" y="187">LiteLLM</text><text x="798" y="271">MEMORIA (Supabase)</text><text x="798" y="363">DADOS (Supabase)</text><text x="798" y="540">n8n e Pipefy</text><text x="258" y="488">Disco do Hub</text><text x="538" y="488">Oficina</text><text x="46" y="328">Conectores</text></g>
<g fill="#43484C" font-size="13"><text x="50" y="81">navegador</text><text x="268" y="81">confere a sessão</text><text x="528" y="81">cadastro e senha</text><text x="276" y="254">arquivos em www/app</text><text x="492" y="254">assistente.js</text><text x="276" y="350">workflows.js</text><text x="492" y="350">agentes.js</text><text x="798" y="207">porta única dos modelos</text><text x="798" y="291">banco do Hub: lê e grava</text><text x="798" y="383">só consulta, 3 exceções</text><text x="798" y="560">alimentam o DADOS</text><text x="258" y="508">conversas, fluxos, artes</text><text x="538" y="508">artes e vídeos</text><text x="46" y="350">Ekyte e MCP de</text><text x="46" y="366">cada pessoa</text></g></svg><figcaption>Linha tracejada: pronto e ainda não publicado. O n8n também recebe chamadas do Hub para disparar rotinas.</figcaption></figure>
### Serviços no servidor
Lido no servidor em 26/12/2026. Todos em contêineres na mesma máquina, administrados com Docker e um painel de contêineres.
@tab Serviço | Papel para o Hub | Estado
HubIA | O sistema. Node 20.20, limite de 2 GB de memória, volumes próprios. | {ar}
Gateway nginx | Recebe tudo, confere a sessão e passa ao Hub quem é a pessoa. Aceita corpo de até 100 MB. | {ar}
Login | Cadastro, senha e sessão. Guarda os dados dele em arquivo. | {ar}
LiteLLM 1.106.0 com Postgres 16 | Porta única para os modelos. Guarda modelos e chaves no Postgres dele. **Sem Redis.** | {ar}
n8n com Postgres 17 | Rotinas e integrações. | {ar}
OpenCode | Atende o chat antigo. | {ar}
Open Design | Ferramenta de design retirada do menu. O servidor segue ligado. | {ar}
Serviço de AI Search e painéis próprios | Auditoria de busca. O Hub cria o trabalho e busca o PDF. | {ar}
Qdrant | Banco vetorial. Uso pelo Hub novo não encontrado no código. | {co}
Contêiner de sincronização em Python | Fica parado esperando comando manual. | {ar}
Hub anterior | Parado, de reserva. Não ligue junto com o novo: as rotinas rodariam em dobro. | {ar}
Oficina | Artes e vídeos. | {lo}
@nota **Capacidade:** 2 processadores, cerca de 7,8 GB de memória com 4 GB livres, disco de 96 GB com 58 GB livres. Em repouso o Hub usa perto de 70 MB. O peso vem do Docker de terceiros e, quando a Oficina subir, do vídeo.

@sec front | Front novo | - | O front novo, tela por tela | O que cada tela mostra e quais rotas ela chama. É o contrato vivo.
O front é uma pasta de arquivos: `www/app`. Não há compilação, pacote nem chave de versão. O servidor entrega JavaScript e CSS com `no-cache` e ETag por conteúdo, então arquivo novo vale no próximo carregamento. O endereço é `#/tela/parte`.
### Como a pasta se organiza
@tab Pasta | O que tem
`js/nucleo` | Chamadas HTTP, rota, estado, formatação. Sem regra de negócio.
`js/casca` | Menu, busca, avisos, perfil, "ver como" e as telas antigas embutidas.
`js/dados` | Leituras compartilhadas: carteira, execuções, decisões.
`js/telas` | Uma por rota.
`js/chat` | Leitura do fluxo de resposta, caixa de texto, documentos e peças.
`js/estudio` | Mesa de criação.
`js/trafego` | Painel de mídia paga.
`js/catalogo.js` | Lista única de agentes, atalhos e ferramentas da tela.
### Rotas que toda tela usa
- Ao abrir: `GET /api/quem-sou`, `/api/assistente/info`, `/api/me`, `/api/assistente/conversas`.
- Trabalhos rodando: `GET /api/wf/jobs?limit=40`, a cada 2,6 s se há algo rodando e a cada 45 s se não há.
- Avisos: `GET /api/alertas`, `/api/inbox?status=open`, `/api/intranet/nao-lidas`, a cada 3 minutos.
### As telas
@tab Tela | O que mostra | Rotas principais
Início | Carteira, fila do dia, continuar de onde parou | `/api/clientes/meus`, `/api/clientes`, `/api/checkins/lista`, `/api/runs`, `/api/meu-dia`
Chat | Conversas e respostas | `/api/assistente/*`, `/api/entregas/chat`, `/api/chat/enviar`, `/api/chat/mcp`, `/api/arquivos/:nome`
Projetos e Projeto | Os clientes da pessoa. Panorama, arquivos e conversas de um cliente | `/api/acervo`, `/api/checkins/lista`, `/api/checkins/detalhe`, `/api/entregas`, `/api/estudio/desenhos`, `/api/cliente/timeline`
Rotinas | Rodando, esperando, terminou, agendadas | `/api/wf/jobs`, `/api/runs`, `/api/agentes/registro`
Execução | Um trabalho: etapas, prévia, documento | `/api/wf/jobs/:id`, `/revisao`, `/retomar`, `/html`
Decisões | Tudo que espera a pessoa | Sete leituras: `/api/rotinas/comentarios`, `/api/rituais/atas`, `/api/account-planning/envios`, `/api/chat/envios`, `/api/dispensas`, `/api/runs`, `/api/wf/jobs`. Ações em `/api/runs/*`, `/api/coordenacao/acao`, `/api/itens/responder`
Entregas | Arquivos próprios e recebidos | `/api/entregas`, `/api/arquivos/:nome`, `/api/assistente/oficina`
Agentes | Cada agente, suas funções e histórico | `/api/assistente/info`, `/api/wf/jobs`, `/api/runs`
Plugins | Conectores da pessoa | `/api/chat/mcp`, `/api/skills`, `/api/agentes`
Estúdio | Mesa de criação de artes | `/api/estudio/*`
GT Commander | Mídia paga por conta | `/api/gt/*`, `/api/trafego/*`
Ajustes | Conta, resumo diário, uso | `/api/digest/prefs`, `/api/digest/enviar`, `/api/estatisticas`
### Telas antigas embutidas
Vinte e uma ferramentas ainda abrem a página da versão anterior dentro de um quadro: aprendizagem, busca, atas, planejamento, check-ins, acervo, lista de clientes, tarefas, central, comunicação, guias, estatísticas, terminal, chamado e as da coordenação. Por isso `/index.html` **precisa continuar no ar** e as funções globais que o quadro chama não podem mudar de nome (`js/casca/embutida.js`).
### Como a tela descobre o que o backend já oferece
O front lê o objeto `recursos` em `GET /api/assistente/info`. O que não vier ligado não aparece. Hoje o servidor **não envia** esse objeto, então tudo conta como desligado. É o item [B1](#b1).
### O que a tela guarda no navegador
Tema, menu recolhido, projetos fixados e recentes, avisos vistos, conversas com o assistente do Estúdio. **Não segue a pessoa para outro computador.** Não há rota de preferências usada para isso.
### Como a tela trata erro
@tab O servidor responde | A tela faz
401, ou redireciona para o login | Janela única: "Sua sessão expirou".
403 | Mostra a mensagem do servidor. No chat, mostra sempre o texto do modo "ver como", mesmo que o motivo seja outro. Ver [correções](#ajustes).
409 | "Já existe algo em andamento." No Estúdio, oferece escolher entre a sua versão e a salva.
413, 429, 502, 503, 504 | Texto próprio para cada um.
Sem rede, ou 60 s sem resposta | Mensagem de conexão.
Lista vazia | Tela vazia com a próxima ação.
O corpo do erro é sempre `{ "error": "frase em português" }`. O front não repete sozinho e não lê `Retry-After`. Só o Estúdio tenta salvar de novo, até 8 vezes.

@sec estado | No ar, pronto e falta | - | O que está no ar, o que está pronto e o que falta | Três colunas para ninguém supor errado.
@tab Área | {ar} | {lo} | {fa}
Front | Casca, Início, Chat, Projetos, Rotinas, Decisões, Entregas, Estúdio, GT Commander, Ajustes | Escolha da função do agente na caixa de texto, visor de peças, aba de artes e vídeos em Entregas | Painel de arquivos do cliente, criar rotina com horário, tela de conexões de IA
Conversa | Motor com ferramentas, web, documentos, aprovação, conectores | Especialista que responde na conversa, métodos carregados sob demanda, régua de qualidade, leitura de mídia por cliente, criação de artes e vídeos | Conversa do time, conversa retomada depois de recarregar a página
Agentes | Fluxos de check-in, busca, estratégia, tráfego, copy e design | Três agentes novos (vídeo, dados e conversão, vendas), 35 métodos | Ferramentas filtradas por agente
API e MCP | 16 ferramentas do MCP e a API `/api/v1` | `hub_metodos` e `hub_midia_cliente` no MCP | Métodos e mídia na API REST
Dados | Schemas novos, views de compatibilidade, leitura mista | Nada pendente de publicação | Escritores externos gravando no MEMORIA, métricas calculadas no banco
Mídia | Painel com dado de anúncio que já existe no DADOS | Regra única de conversão (`modules/midia.js`) em conversa, check-in e entregas | Coletor oficial de Meta e Google, WhatsApp como conversão no painel
Peças | Estúdio com exportação | Estúdio que decide quem faz (mesa, vídeo, peça, texto), fotos vindas do site do cliente, Oficina com artes e vídeo com voz | Geração de imagem por IA: não há modelo de imagem ligado
@cuidado O que está em {lo} ainda não está todo no Git. Os arquivos `modules/habilidades.js`, `perfis.js`, `midia.js`, `oficina.js`, `fotos-cliente.js`, `pagina.js`, `qualidade.js`, a pasta `modules/skills` e a pasta da Oficina só existem na máquina de desenvolvimento até o próximo envio. Um clone do repositório hoje não traz esse conjunto.
