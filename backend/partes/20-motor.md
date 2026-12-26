@sec motor | Uma pergunta por dentro | Motor de IA | Uma pergunta, do clique à resposta | O caminho completo de um `POST /api/assistente/turno`, na ordem em que acontece.
O motor é nosso. Fica em dois arquivos: `assistente.js` (o laço) e `assistente-ferramentas.js` (o que o modelo pode fazer). Não usa biblioteca de agente. Ele fala com o LiteLLM no formato da OpenAI (`/chat/completions`) e executa as ferramentas dentro do próprio Hub.
@passos
* A tela envia o pedido :: Corpo em JSON com `mensagem` e, se houver, `conv`, `cliente`, `modelo`, `anexos`, `fontes`, `skill`, `agente`, `regenerar` ou `editar`. O campo a campo está em [Contrato do fluxo](#stream).
* O servidor decide se pode começar :: Quem é a pessoa vem do cabeçalho do gateway, nunca do corpo. Recusa com 413 se passar de 14 MB, 429 se a pessoa já tem 4 respostas ao mesmo tempo, passou de 60 mensagens em 10 minutos ou se há 16 respostas no Hub inteiro. Recusa com 409 se aquela conversa já está respondendo.
* Grava antes de responder :: A mensagem da pessoa vai para o disco **antes** de a resposta começar. Se cair depois disso, a pergunta não se perde.
* Monta a instrução do sistema :: Nesta ordem: identidade (a da Sofia, ou a do especialista chamado, com o jeito dele de pensar), como trabalhar, índice dos métodos, peças e vídeos (só se a Oficina estiver ligada), régua de qualidade, como responder, segurança, data e nome da pessoa, modo escolhido, contexto da tela, avisos técnicos, método por intenção e, por fim, o texto inteiro do método escolhido. // As partes que não mudam ficam no começo de propósito: é o que permite ao provedor cobrar mais barato pela parte repetida (cache). **Não ponha data, nome de cliente ou número de pedido no início.**
* Junta o histórico :: As últimas 28 mensagens, até 90 mil caracteres. Anexos entram inteiros nas 3 mensagens mais recentes e com 6 mil caracteres nas anteriores. Não há resumo feito por IA. Se o total passar de 320 mil caracteres, os resultados antigos de ferramenta são encurtados, menos os 4 últimos.
* Escolhe o modelo :: Pega a fila do modo pedido (automático, rápido ou profundo). Modelo que falhou duas vezes seguidas vai para o fim da fila por 2 minutos. Troca para o próximo se vier erro HTTP, queda de rede, 90 segundos sem nenhum dado ou um modelo gratuito no lugar do pedido.
* Chama o LiteLLM :: `POST /chat/completions` com `model`, `messages`, `stream: true`, `stream_options.include_usage: true`, `max_tokens: 8000`, `tools` e `tool_choice: "auto"`. Não manda `temperature`. Não manda ainda quem é a pessoa: ver [Modelos e gateway](#modelos).
* Executa as ferramentas pedidas :: Leituras em paralelo, 4 por vez. As que gravam vão depois, uma de cada vez. Cada resultado volta ao modelo com até 24 mil caracteres. Se o modelo repetir a mesma leitura, o motor devolve o resultado que já tem, avisa na terceira vez e desliga as ferramentas na quarta.
* Pede permissão para gravar :: Ferramenta que grava em outro sistema pausa a resposta e manda o evento `aprovacao`. A pessoa escolhe permitir, permitir nesta conversa ou negar. Sem resposta em 5 minutos, conta como negado.
* Repete até terminar :: No máximo 14 passos, 30 chamadas de ferramenta e 6 minutos por resposta.
* Fecha e grava :: Manda `fim` com a mensagem completa e grava a conversa em disco, com os tokens gastos. Na primeira resposta de uma conversa, pede um título curto ao modelo rápido.

### O que acontece quando algo falha
@tab Situação | O que o motor faz
O primeiro modelo falha | Passa ao próximo da fila na mesma resposta. Não volta ao anterior.
Todos falham | Manda `erro` com a mensagem e guarda a parte que já saiu.
A pessoa clica em parar | Corta na hora e guarda o que saiu, marcado como interrompido.
A pessoa recarrega a página | **Corta a resposta no servidor.** Não há reconexão a uma resposta em andamento.
O Hub reinicia | A resposta em andamento se perde do ponto em que estava. As aprovações pendentes também.
Uma ferramenta demora | Prazo de 60 segundos, ou o prazo próprio dela. O erro volta ao modelo, que segue sem aquele dado.
### Onde a conversa fica
`/app/data/assistente/<pessoa>/<id>.json`, mais `_indice.json` com a lista. A escrita é feita em um arquivo temporário e depois renomeada, então nunca fica pela metade. Imagem anexada vai junto, dentro do JSON. Só a pessoa dona lê. Não há prazo de exclusão.

@sec limites | Limites e valores | - | Limites e valores do motor | Os números que estão no código, com o nome da variável quando dá para mudar sem publicar.
@tab O que | Valor | Muda por variável?
Tamanho da mensagem | 20 mil caracteres | não
Corpo do pedido | 14 MB | não
Anexos | 5 por mensagem. Texto e PDF até 150 mil caracteres, imagem até 4 MB | não
PDF | Só o texto que dá para extrair. Sem leitura de imagem (OCR) | não
Respostas ao mesmo tempo | 4 por pessoa, 16 no Hub | não
Mensagens | 60 por pessoa em 10 minutos | não
Passos por resposta | 14 | não
Chamadas de ferramenta | 30 por resposta | não
Tempo por resposta | 6 minutos, conferido no começo de cada passo | não
Silêncio do modelo | 90 segundos e troca de modelo | não
Prazo de uma ferramenta | 60 segundos, ou o prazo próprio | não
Resultado de ferramenta | 24 mil caracteres | não
Resposta do modelo | 8 mil tokens por passo | não
Sinal de vida no fluxo | a cada 15 segundos | não
Fila de modelos | três nomes por modo | `ASSISTENTE_MODELOS_AUTO`, `_RAPIDO`, `_PROFUNDO`
Pasta das conversas | `/app/data/assistente` | `ASSISTENTE_DIR`
Editor JEV | 20 pedidos por minuto por pessoa, 90 s por modelo | `JEV_LIMITE_MIN`
Fluxos em segundo plano | 4 ao mesmo tempo no Hub inteiro | não
Etapa de um fluxo | 5 minutos, 2 tentativas | não
API para agentes de fora | 120 chamadas por minuto por token, 1 MB por pedido, 85 s por ferramenta | não
@nota Todos os contadores ficam na memória do processo. Reiniciar zera. Com duas cópias do Hub, cada uma contaria sozinha.

@sec stream | Contrato do fluxo de resposta | - | O contrato do fluxo de resposta | Enquanto este formato for respeitado, dá para trocar o motor inteiro sem mexer na tela.
### Pedido
```
POST /api/assistente/turno
{
  "conv":      "id da conversa, ausente se for nova",
  "mensagem":  "texto",
  "cliente":   "nome do cliente aberto na tela, opcional",
  "modelo":    "auto | rapido | profundo",
  "skill":     "id do método, por exemplo midia-auditoria, opcional",
  "agente":    "id curto do agente, por exemplo madmax, opcional",
  "fontes":    { "web": true, "hub": true, "mcp": ["nome do conector"] },
  "anexos":    [ { "nome": "a.pdf", "tipo": "application/pdf", "tamanho": 1234, "base64": "..." } ],
  "regenerar": false,
  "editar":    "id da mensagem que será reescrita, opcional"
}
```
O método escolhido continua valendo nas duas mensagens seguintes da mesma conversa.
### Resposta
`Content-Type: text/event-stream`. Cada evento é uma linha `data: {json}`. O campo `t` diz o tipo. A cada 15 segundos vem uma linha `: ping`.
@tab Campo t | Outros campos | O que a tela faz
`inicio` | `turno`, `conv`, `titulo`, `msgUser`, `modelo` e, com especialista, `agente` {ar} | Guarda os ids, cria a conversa na lista e assina a resposta com o rosto de quem fala.
`status` | `texto` | Troca o texto de "pensando".
`texto` | `d` | Acrescenta o pedaço à resposta.
`descartar` | `ate` | Corta a resposta naquela posição. Acontece quando o modelo escreveu algo e depois decidiu usar uma ferramenta.
`raciocinio` | `d` | Ignorado pela tela.
`passo` | `id`, `nome`, `rotulo`, `grupo`, `estado`, `escrita`, `ms`, `resumo`, `detalhe` e, às vezes, `documento` ou `peca` | Cria ou atualiza a linha daquela etapa. `documento` vira um cartão de documento. `peca` vira um cartão de arte ou vídeo.
`aprovacao` | `id`, `passo`, `nome`, `rotulo`, `grupo`, `args` | Mostra os três botões de decisão.
`titulo` | `conv`, `titulo` | Renomeia a conversa.
`fim` | `conv`, `msg` | Troca a resposta ao vivo pela versão final.
`erro` | `mensagem`, `msg` | Mostra a mensagem e mantém a parte pronta.
Estados de um passo: `rodando`, `aguardando`, `ok`, `erro`, `negado`. Tipo de evento desconhecido é ignorado, então dá para acrescentar evento novo sem quebrar a tela.
### Controle
```
POST /api/assistente/aprovar   { "turno": "...", "id": "...", "decisao": "permitir | sempre | negar" }
POST /api/assistente/parar     { "turno": "..." }
```
### Outras rotas do chat
@tab Rota | Para quê
`GET /api/assistente/info` | O que a tela pode oferecer: modelos, fontes, conectores, sugestões, métodos (`habilidades`), se a Oficina está ligada (`pecas`) e se a IA está configurada.
`GET /api/assistente/conversas` | Lista da pessoa.
`GET`, `PATCH`, `DELETE /api/assistente/conversas/:id` | Abrir, renomear ou agrupar, apagar.
`POST /api/assistente/feedback` | Voto e observação de até 500 caracteres. Vai para a conversa e para a auditoria.
`GET /api/assistente/metodo?id=` | O texto de um método. {ar}
`/api/assistente/oficina/*` | Acompanhar, refazer e baixar peças. {ar}
@cuidado O fluxo precisa passar sem ser acumulado no caminho. O Hub manda `X-Accel-Buffering: no`. Qualquer proxy novo na frente precisa respeitar isso e ter tempo limite maior que 6 minutos.

@sec ferramentas | Ferramentas do modelo | - | O que o modelo pode fazer | Cada ferramenta roda com a permissão de quem perguntou. O modelo não tem acesso próprio.
@tab Ferramenta | O que faz | Pede aprovação? | De onde vem
`calcular` | Faz a conta. O modelo não calcula de cabeça. | não | no próprio Hub
`criar_documento`, `continuar_documento`, `ajustar_documento` | Escreve um documento ao lado da conversa, até 240 mil caracteres | não | memória da resposta
`usar_metodo` {ar} | Carrega o texto de um método | não | `modules/habilidades.js`
`criar_artes`, `criar_video` {ar} | Gera peças e guarda em Entregas | não | Oficina
`imagens_cliente` {ar} | Marca e fotos já guardadas do cliente | não | disco do Estúdio
`buscar_na_web`, `ler_pagina` | Pesquisa e leitura de página pública | não | `web-busca.js`
`listar_clientes` | Carteira de quem pergunta | não | banco
`dados_cliente` | Ficha e números do cliente | não | banco
`checkins_cliente` | De 1 a 8 check-ins | não | banco
`midia_cliente` {ar} | Meta e Google do cliente, com alertas | não | `modules/midia.js`
`ranking_risco` | Clientes por risco | não | banco
`esquema_banco`, `consultar_banco` | Lista as tabelas permitidas e roda uma consulta de leitura | não | função de consulta no banco
`hub_quem_sou`, `hub_dossie_cliente`, `hub_ler_planning`, `hub_listar_rituais`, `hub_listar_atas`, `hub_ler_ata`, `hub_acervo_listar`, `hub_acervo_ler` | Leituras do Hub | não | `agentes.js`
`hub_criar_ata`, `hub_atualizar_ata`, `hub_acervo_salvar` | Grava rascunho de ata ou nota | **sim** | `agentes.js`
`ekyte_*` | Tarefas do Ekyte. Sem o acesso pessoal cadastrado, só leitura | **sim, para gravar** | MCP do Ekyte
`<conector>__<ferramenta>` | O que a pessoa conectou em Plugins: até 8 conectores, 60 ferramentas cada | **sim, para gravar** | MCP da pessoa
### A consulta ao banco feita pela IA
O modelo escreve um `SELECT`. O Hub confere a consulta, limita a 31 tabelas e visões, exige período nas pesadas, coloca `LIMIT 200` e executa por uma função do banco, com até 500 linhas. **A definição dela existe só no banco**, não no repositório. O nome, como ler e o que conferir estão no anexo. {co}
Ela consulta o banco DADOS. O que existe só no MEMORIA não aparece para o modelo por esse caminho.
