@sec skills | Skills no servidor | - | Skills no servidor | Onde ficam, como são lidas, quem usa e como criar uma nova sem reiniciar nada.
Existem **dois conjuntos de skills** no servidor. São de épocas diferentes e atendem chats diferentes. Quase toda confusão vem de tratar os dois como um só.
@tab Pergunta | Métodos do front novo {lo} | Skills do chat antigo {ar}
Pasta dentro do contêiner | `/app/modules/skills/<id>/SKILL.md` | `/app/hub/skills` (142 itens), `/app/hub/skills-claude` (116), `/app/hub/agents` (37)
De onde vem | Pasta `modules/` do código, montada só para leitura | Pastas `.agents/skills`, `.claude/skills` e `.opencode/agents` do repositório, montadas só para leitura
Quem lê | `modules/habilidades.js` | O chat antigo, em `/api/chat`
Quantas | 35, escolhidas e reescritas no método da casa | Mais de 250, muitas genéricas ou de desenvolvimento
Como chega ao modelo | Uma linha por método no índice. O texto inteiro só quando vai ser usado | O texto inteiro da skill chamada, até 24 mil caracteres, dentro da pergunta
Executa algo? | Sim, porque o modelo usa as ferramentas do Hub | Não. É só texto
Cache | 15 segundos | Pela data do arquivo
O front novo **não usa** o segundo conjunto. Ele aparece apenas como lista na tela Plugins, por `/api/skills` e `/api/agentes`.
@nota No servidor, em 26/12/2026, a pasta `/app/modules/skills` ainda não existe. Os 35 métodos chegam na próxima publicação completa. Até lá a conversa funciona sem método.
### O formato de um método
Um arquivo de texto com um cabeçalho e cinco partes. Este é um dos reais, resumido:
```
---
name: midia-cpa
description: Investigação de custo por lead, CPA ou queda de resultado em mídia paga. Use quando o custo subiu...
agente: madmax
titulo: Por que o custo subiu
resumo: Acha a causa do custo por resultado ter subido e o que fazer nesta semana
exemplo: O custo por lead subiu. Descubra por quê
---
## Essencial
Siga a ordem e pare na primeira causa que explica o tamanho da mudança: verba, tráfego, conversão...
## Dados
midia_cliente (foco geral, depois criativos e termos), checkins_cliente...
## Como pensar
Calcule a decomposição: variação do custo por clique e variação da taxa...
## Entrega
**A causa** em uma frase com a conta. **Como sei**: tabela antes e depois...
## Antes de entregar
A soma dos efeitos explica a subida? Se explica menos da metade, diga que a causa principal ainda não apareceu.
```
@tab Campo do cabeçalho | Obrigatório? | Para que serve
`agente` | sim | De quem é. Precisa ser um dos onze ids curtos: `kora`, `madmax`, `agatha`, `mona`, `glauber`, `sherlock`, `ada`, `dale`, `ropre`, `rufino`, `sentinela`.
`titulo` | sim | O nome que a pessoa vê.
`resumo` | recomendado | A linha que entra no índice do modelo e na tela. É por ela que o modelo decide usar.
`exemplo` | opcional | Sugestão que aparece na caixa de texto.
`description` | opcional | Descrição completa, guardada junto.
`name` | não é lido | O id de verdade é o nome da pasta: letras minúsculas, números e hífen, de 3 a 40.
@cuidado Arquivo com cabeçalho errado, sem `agente` válido ou sem `titulo` é **ignorado sem aviso no log**. Se um método novo não apareceu, confira isso primeiro.
### Como o motor usa
@passos
* O índice vai na instrução :: Uma linha por método, agrupada por área. Todos juntos ocupam pouco e o texto é estável, então aproveita o cache do provedor.
* O modelo escolhe, ou a pessoa escolhe :: O modelo chama a ferramenta `usar_metodo` com o id. Ou a pessoa escolhe a função na caixa de texto, e aí o texto inteiro já entra na instrução.
* O texto inteiro entra só quando usado :: Perto de 400 tokens por método, em média.
* O mesmo arquivo serve ao fluxo :: Em segundo plano, o Hub tira a parte "Dados" e as frases que citam ferramentas, porque ali os dados já foram coletados por código. O resto é igual.
* O mesmo arquivo serve a quem está fora :: Pelo MCP, na ferramenta `hub_metodos`.

### Criar, mudar e publicar um método
- Crie a pasta com o arquivo no código, em `modules/skills/<id>/SKILL.md`.
- Rode os testes (`node --test test/ testes/`). Eles conferem cabeçalho e agente.
- Publique. Como a pasta é montada de fora da imagem, basta o arquivo chegar ao servidor. Vale em até 15 segundos, sem reiniciar.
- Volte atrás recolocando o arquivo anterior. Por isso ele precisa estar no Git: ver [D10](#d10).
### Regras de conteúdo
- Nada de cliente dentro de um método. Método é da casa, dado é do banco.
- Todo método diz o que conferir antes de entregar.
- Skill baixada de fora não entra direto. Leia o arquivo inteiro, procure instrução escondida, comando de terminal, endereço externo e texto em outro idioma, e reescreva no formato acima.
### Os 35 métodos
@tab Método (id) | Nome na tela | O que entrega | Agente | Roda em segundo plano
`estrategia-concorrentes` | Concorrentes | O que eles prometem, onde são fracos e que espaço sobra | Kora Kotler, estratégia | sim, `entrega-estrategia`
`estrategia-diagnostico` | Diagnóstico do cliente | O que trava o crescimento agora, com causa, prova e caminho | Kora Kotler, estratégia | sim, `entrega-estrategia`
`estrategia-lancamento` | Lançamento | Do aquecimento ao pós, com peças, canais e quem faz o quê | Kora Kotler, estratégia | sim, `entrega-estrategia`
`estrategia-trimestre` | Plano do trimestre | Meta, aposta, prioridades e ritmo de acompanhamento | Kora Kotler, estratégia | sim, `entrega-estrategia`
`midia-auditoria` | Auditoria da conta | Nota, o que trava o resultado e o que mudar primeiro, com os números da conta | Mad Max, mídia paga | sim, `entrega-trafego`
`midia-cpa` | Por que o custo subiu | Acha a causa do custo por resultado ter subido e o que fazer nesta semana | Mad Max, mídia paga | sim, `entrega-trafego`
`midia-criativos` | Análise de criativos | O que está cansando, o que escalar e o que produzir a seguir | Mad Max, mídia paga | sim, `entrega-trafego`
`midia-plano` | Plano de mídia | Canais, campanhas, verba, criativos e meta para o próximo mês | Mad Max, mídia paga | sim, `entrega-trafego`
`midia-relatorio` | Leitura da semana | O que mudou, por quê e o que faço agora, pronto para mandar | Mad Max, mídia paga | sim, `entrega-trafego`
`midia-termos` | Termos de busca | Negativas, novos termos e o que as pessoas procuram de verdade | Mad Max, mídia paga | sim, `entrega-trafego`
`midia-verba` | Remanejar verba | De onde tirar, para onde levar, em que passo, sem perder resultado | Mad Max, mídia paga | sim, `entrega-trafego`
`copy-anuncios` | Anúncios prontos | Três ângulos de verdade, ganchos, textos completos e o que testar | Agatha, copy | sim, `entrega-copy`
`copy-conteudo` | Conteúdo para redes | Pauta com motivo, carrosséis e legendas prontos para publicar | Agatha, copy | sim, `entrega-copy`
`copy-mensagens` | E-mail e WhatsApp | Sequência completa, com assunto, texto, hora e regra de parada | Agatha, copy | sim, `entrega-copy`
`copy-oferta` | Montar a oferta | Transforma o que o cliente vende em uma oferta difícil de recusar e honesta | Agatha, copy | sim, `entrega-copy`
`copy-pagina` | Página de venda | Texto completo de página, seção por seção, na ordem em que a dúvida aparece | Agatha, copy | sim, `entrega-copy`
`copy-revisao` | Revisar um texto | Deixa claro, específico e com voz humana, e explica o que mudou | Agatha, copy | não
`arte-critica` | Avaliar uma peça | Diz o que segura o resultado da peça e como consertar | Mona, design | não
`arte-direcao` | Direção de arte | Conceito, referência em palavras e briefing que o designer executa sem perguntar | Mona, design | sim, `entrega-design`
`arte-pecas` | Peças prontas | Anúncios, stories e carrosséis finalizados na marca do cliente, em PNG | Mona, design | não
`video-animado` | Vídeo com voz | Vídeo curto pronto, com narração, legenda e trilha, na marca do cliente | Glauber, vídeo | não
`video-ganchos` | Ganchos | Vinte começos de vídeo, agrupados por tese, com os melhores marcados | Glauber, vídeo | não
`video-ia` | Prompt para IA de vídeo | Prompts prontos para gerar cenas em ferramentas de vídeo com IA | Glauber, vídeo | não
`video-roteiro` | Roteiro para gravar | Falas, cenas, enquadramento e texto na tela para o cliente gravar no celular | Glauber, vídeo | não
`busca-conteudo` | Pauta de busca | Temas que trazem comprador, agrupados, com ordem de produção | Sherlock Rank, busca e IA | não
`busca-pagina` | Otimizar uma página | O que mudar na página para aparecer no Google e nas respostas de IA | Sherlock Rank, busca e IA | não
`conversao-pagina` | Por que não converte | Acha onde a página perde gente e dá os textos e testes na ordem certa | Ada, dados e conversão | não
`dados-rastreamento` | Medição e rastreamento | O que precisa ser medido, como configurar e como conferir se está certo | Ada, dados e conversão | não
`conta-proposta` | Proposta comercial | Proposta clara, com escopo fechado, preço, prazo e o que fica de fora | Dale, vendas e retenção | não
`retencao-reguas` | Trazer de volta | Réguas de pós-venda, recompra e recuperação, com mensagem e gatilho | Dale, vendas e retenção | não
`venda-atendimento` | Roteiro de atendimento | O que falar do primeiro contato ao fechamento, com respostas prontas | Dale, vendas e retenção | não
`venda-objecoes` | Responder objeções | As objeções de verdade, com resposta, pergunta e prova | Dale, vendas e retenção | não
`conta-ensaio` | Ensaiar o check-in | Simula a reunião com as perguntas difíceis que este cliente faria | Ro Peritto, conta | não
`conta-objetivo` | Objetivo do cliente | A frase que diz aonde ele quer chegar, com a prova de onde saiu | Ro Peritto, conta | não
`conta-handoff` | Passagem de bastão | O que foi vendido, o que foi prometido e o que perguntar no primeiro encontro | Rufino Padrinho, conta | não

@sec fluxos | Agentes e fluxos | - | Agentes e fluxos em segundo plano | O agente é uma persona com métodos. O fluxo é um trabalho longo, com etapas e revisão.
### Três listas que precisam andar juntas
O mesmo agente tem três ids, um em cada lugar. Se criar ou renomear um agente, mude os três.
@tab Agente | Na tela (`catalogo.js`) | Nos métodos (`habilidades.js`) | No registro (`agentes-registro.js`) | Onde roda
Sofia | `sofia` | não tem | `sofia` | conversa
Ro Peritto | `ro-peritto` | `ropre` | `checkin-ropre` | conversa e fluxo
Sherlock Rank | `sherlock-rank` | `sherlock` | `ai-search` | conversa e fluxo, com serviço externo
Kora Kotler | `kora` | `kora` | `entrega-estrategia` | conversa e fluxo
Mad Max | `mad-max` | `madmax` | `entrega-trafego` | conversa e fluxo
Agatha | `agatha` | `agatha` | `entrega-copy` | conversa e fluxo
Mona | `mona` | `mona` | `entrega-design` | conversa e fluxo
Rufino Padrinho | `rufino` | `rufino` | `csm-account` | conversa e **n8n**
Sentinela | `sentinela` | `sentinela` | `sentinela-carteira` | conversa e fluxo com agenda
Glauber {lo} | `glauber` | `glauber` | não está | conversa
Ada {lo} | `ada` | `ada` | não está | conversa
Dale {lo} | `dale` | `dale` | não está | conversa
### O que muda quando a pessoa escolhe um agente
{lo} **Chamou o agente na conversa, a resposta vem na conversa.** Trabalho em segundo plano só acontece quando a pessoa troca o seletor da caixa de texto de "Conversar" para "Pedir um trabalho". São dois caminhos separados no servidor:
@tab A pessoa escolhe | A tela chama | O que roda
Conversar | `POST /api/assistente/turno` com `agente` | O motor da conversa, com a persona do especialista
Pedir um trabalho | `POST /api/wf/jobs` ou, no Rufino, `POST /api/runs/start` | Um fluxo do Hub, ou a rotina do n8n
Ro Peritto e Sherlock Rank continuam como eram: a tela deles abre direto no trabalho. Não mude os dois.
A persona de cada especialista fica em `modules/perfis.js`, com cinco partes: quem é, como pensa, o que faz primeiro, o que entrega e para quem passa o que não é dele. O motor troca a identidade da Sofia por essa, põe os métodos dele antes dos métodos dos colegas e grava `agente` em cada mensagem. A Sofia continua sendo a generalista, sem perfil.
**As ferramentas ainda são as mesmas para todos.** Filtrar por agente é o que resta do item [B3](#b3).
### Como um fluxo anda
@tab Estado gravado | O que está acontecendo | Próximo
`coletando` | Código lê banco, check-ins, mídia e notas. Sem IA na maior parte | `aguardando_revisao`, ou `montando` se o fluxo não tem revisão
`aguardando_revisao` | Parado. Espera a pessoa conferir os dados | `montando`, ou `coletando` se pedirem ajuste
`montando` | A IA escreve um JSON pequeno. O código valida, calcula e desenha o documento | `pronto`
`pronto` | Documento em HTML, com versões | fim
`falhou` | Uma etapa crítica não terminou | a pessoa pode retomar
`interrompido` | O Hub reiniciou no meio | a pessoa retoma do ponto em que parou
O princípio vale para todos: **a IA escreve só um JSON pequeno. Conta, layout, marca e conferência de fonte são código.** É o que segura qualidade e custo.
### Onde ficam e quais os limites
- Cada trabalho é um arquivo em `/app/data/workflows/<id>.json`, com as versões do documento ao lado (`<id>.v1.html`).
- Quatro trabalhos ao mesmo tempo no Hub inteiro. O quinto recebe 429.
- Cada etapa tem 5 minutos e 2 tentativas. Falha comum vira aviso e o fluxo segue. Falha em etapa crítica para.
- Quem lê: a pessoa dona, administração e quem tem o cliente. Quem altera: a dona e a administração.
- Não há fila externa. Tudo roda no mesmo processo da tela.
### Rotas
```
GET    /api/wf/modelos
POST   /api/wf/jobs            { "modelo": "entrega-trafego", "metodo": "midia-auditoria", "cliente": "...", "pedido": "até 600 caracteres" }
GET    /api/wf/jobs            GET /api/wf/jobs/:id        DELETE /api/wf/jobs/:id
POST   /api/wf/jobs/:id/revisao   { "acao": "seguir | reajustar", "comentario": "...", "dados": {}, "arquivos": [] }
POST   /api/wf/jobs/:id/retomar
GET    /api/wf/jobs/:id/html?v=2&dl=1
```
### Os sete fluxos
@tab Fluxo | O que faz
`checkin-ropre` | Monta o check-in do cliente: 7 etapas de coleta e 6 de montagem
`ai-search` | Auditoria de busca e IA em serviço externo. Acompanha por até 20 minutos e guarda o PDF
`sentinela-carteira` | Resumo semanal da carteira para cada coordenação
`entrega-estrategia`, `entrega-trafego`, `entrega-copy`, `entrega-design` | Entrega de cada área, com 10 etapas de coleta e montagem com um método
### O que o agente aprende
Cada decisão de revisão vira uma linha em `/app/data/agentes/decisoes.jsonl`. A memória por cliente guarda até 60 itens e entra nos próximos trabalhos daquele cliente. Rotas: `GET`, `POST` e `DELETE /api/memoria/cliente`.

@sec modelos | Modelos e gateway | - | Modelos e gateway | Uma porta só para a IA. Hoje ela tem nomes que não respondem.
Toda chamada de IA do Hub passa pelo **LiteLLM**, um serviço que fala com vários provedores no mesmo formato. O Hub conhece apenas um endereço e uma chave: `LITELLM_VIRTUAL_KEY`. Trocar de provedor não deveria exigir mudança no Hub.
### Teste real de 26/12/2026
Uma pergunta mínima em cada nome usado no código, com a chave do Hub:
@tab Nome no código | Resposta | O que significa
`deepseek-v4-1-flash` | 200 em 2,9 s | funciona
`deepseek-v4-flash-0731` | 200 em 1,8 s | funciona
`muse-spark-13-contrib` | 400, modelo inexistente no provedor | o nome de destino mudou ou saiu do catálogo
`gpt-6.1-terra` | 403 | não está cadastrado para a chave do Hub
`gpt-5.6-terra` | 429, sem crédito no provedor | cadastrado, falta crédito
`jev` | 403 | o apelido nunca foi criado. O código novo já não pede esse nome {lo}
@cuidado **Consequência hoje.** Os fluxos e a leitura de imagem têm `gpt-6.1-terra` em primeiro lugar. Toda chamada perde uma tentativa antes de cair no DeepSeek. A leitura de imagem depende do DeepSeek, e não confirmamos que ele enxerga imagem. {co}
### Quem usa qual fila
@tab Ponto do Hub | Fila padrão | Variável
Conversa, automático e profundo | `deepseek-v4-1-flash`, `deepseek-v4-flash-0731`, `muse-spark-13-contrib` | `ASSISTENTE_MODELOS_AUTO`, `ASSISTENTE_MODELOS_PROFUNDO`
Conversa, rápido | `deepseek-v4-flash-0731`, `deepseek-v4-1-flash` | `ASSISTENTE_MODELOS_RAPIDO`
Fluxos e textos internos | `gpt-6.1-terra`, `deepseek-v4-flash-0731`, `deepseek-v4-1-flash` | `WORKFLOW_MODELS`
Leitura de imagem | `gpt-6.1-terra`, `deepseek-v4-1-flash` | `VISION_MODEL`
Estúdio, quem monta as artes {lo} | `deepseek-v4-1-flash`, `deepseek-v4-flash-0731` | `ESTUDIO_AGENTE_MODELO`
Estúdio, roteador, e outros pedidos curtos em JSON {lo} | `JEV_GATEWAY_MODEL`, `deepseek-v4-flash-0731`, `deepseek-v4-1-flash`, `gpt-6.1-terra` | `JEV_*`
Chat antigo | `muse-spark-13-contrib`, `deepseek-v4-1-flash`, `deepseek-v4-flash-0731` | `MODEL_EXCLUDE`
Nenhuma dessas variáveis está definida em produção. Valem os padrões do código.
@cuidado Nos fluxos existe uma **lista fechada de nomes aceitos** no código. Se você puser em `WORKFLOW_MODELS` um nome fora dela, ele é descartado sem aviso. Para usar apelidos, essa lista precisa aceitar o prefixo `hub-`. É uma linha.
### O que o gateway tem e o que falta
@tab Ponto | Hoje | O que fazer
Versão | 1.106.0, instalada pela etiqueta móvel `main-latest` | Fixar a versão. Uma recriação do contêiner hoje pode trazer outra versão sem ninguém pedir
Cadastro de modelos | No Postgres dele (`STORE_MODEL_IN_DB`). O arquivo de configuração tem um modelo só | Exportar para arquivo versionado, para conseguir recriar
Chaves | Uma para tudo | Uma por uso: conversa, fluxos, estúdio, rotinas
Teto de gasto | Não consegui ler o teto da chave atual. {co} | Teto mensal por chave
Quem gastou | O Hub não manda quem é a pessoa | Mandar `user` e `metadata` em cada chamada
Redis | Não há | Dispensável com uma cópia do gateway. Obrigatório com duas
Apelidos | O código usa o nome do modelo | `hub-rapido`, `hub-padrao`, `hub-forte`, `hub-visao`
### A mudança mínima no código
São quatro pontos que montam o pedido: `assistente.js`, a função `iaChat` do servidor, `jev.js` e a consulta em linguagem natural. Em cada um:
```
body.user = pessoa;                             // quem pediu
body.metadata = { session_id: conversa,         // mantém a mesma conta na mesma conversa
                  area: "conversa",             // conversa | fluxo | estudio | rotina
                  agente: agente || "sofia" };
```
O pote de assinaturas inteiro se apoia nisso. Ver [o capítulo do pote](#pote).
### Regras do motor
- Nenhum modelo gratuito, nem como reserva. O código recusa pelo nome e confere também o nome que voltou.
- `temperature` não é enviado, menos no JEV, que manda 0,3. Modelos novos de alguns provedores recusam esse campo com erro 400. Ligar `drop_params: true` no LiteLLM resolve sem mexer no código.
- `tool_choice` é sempre `auto`. Forçar uma ferramenta dá erro em modelos novos.
- Modelo que devolve o próprio raciocínio exige que ele volte igual no passo seguinte. Hoje guardamos só `reasoning_content`. Antes de pôr Claude na conversa, é preciso devolver também os blocos de raciocínio dele, sem alterar.
- Trocar de modelo só entre passos. Nunca repetir sozinho uma ação que grava.

@sec estudio | Estúdio | - | Estúdio: quem faz cada pedido e o que fica guardado | Uma mesa de criação com conversa. O JEV recebe o pedido e decide quem executa.
### Quem faz o quê
{lo} O JEV é o **roteador**. Ele lê o pedido, a conversa e se há artes na mesa, e escolhe uma de quatro rotas. É uma chamada curta ao modelo rápido. Ajuste simples ("deixe o título mais curto") nem passa por ela. Se o roteador falhar, uma regra por palavra-chave decide.
@tab Rota | Quando | Quem executa | O que sai
`mesa` | Criar ou mudar arte parada. É o caminho normal | O modelo que raciocina, com os métodos de copy e de direção de arte e a lista de fotos | Artes editáveis na mesa
`video` | Vídeo ou animação para sair pronto | Glauber, no motor da conversa, com a [Oficina](#oficina) | MP4 com voz, dentro da conversa do Estúdio
`pecas` | Imagem que a mesa não desenha: conversa de WhatsApp, gráfico, agenda | Mona, no motor da conversa, com a Oficina | PNG, com botão para pôr na mesa
`especialista` | A resposta é texto: legenda, roteiro, plano, opinião | Agatha, Kora, Mad Max, Glauber, Ada ou Dale | Texto ou documento
Sem a Oficina, `pecas` vira `mesa`, e `video` entrega o roteiro completo e avisa. As três rotas de especialista usam a função `responder()` de `assistente.js`: é o **mesmo motor da conversa**, com as mesmas ferramentas e limites, sem criar conversa salva. Ferramenta que grava em outro sistema é recusada ali, porque só o chat tem a tela de aprovação.
### De onde vêm as fotos
Nunca de banco de imagem. Primeiro as já guardadas daquele cliente. Se nenhuma combina com o pedido, `modules/fotos-cliente.js` lê o site do próprio cliente (o endereço cadastrado na marca, ou o que a pessoa escreveu): a primeira página e até três páginas que falam do assunto. Guarda até 8 imagens com pelo menos 420 pixels no menor lado, com `origem: "site"`, e não relê o mesmo assunto por 7 dias. A tela avisa que as fotos vieram do site. A leitura passa pela mesma proteção da busca na web, que recusa endereço interno.
### Conferência antes de aparecer
O código confere o que o modelo escreveu: frase pronta, promessa sem prova, chamada comprida ou repetida. Se reprovar, o modelo refaz **uma vez** com a lista do que corrigir, e só então a pessoa vê.
### A rota
```
POST /api/estudio/canvas
{ "mensagem", "cliente": { "id", "nome" }, "desenho": {...}, "selecao": {...}, "anexos": [ { "ref", "nome" } ],
  "historico": [ { "papel": "u | a", "texto", "pecas": [ { "id", "tipo", "titulo" } ] } ] }
```
A resposta é uma linha de JSON por evento (`application/x-ndjson`). Tipo desconhecido é ignorado pela tela.
@tab Campo tipo | Outros campos | O que a tela faz
`passo` | `texto` | Mostra o que está acontecendo
`acao` | `acao` | Cria ou muda uma arte. A tela valida e desenha
`fala` | `texto` e, do especialista, `agente`, `parcial`, `fontes` | Texto da resposta. Com `parcial`, substitui o anterior
`peca` | `peca: { id, tipo, titulo }` | Cartão que acompanha a produção sozinho
`documento` | `documento` | Cartão de documento
`vivo` | nenhum | Sinal a cada 15 segundos, para a conexão não cair
`fim` | `sugestoes`, `modelo`, `ms` | Encerra e mostra os próximos pedidos
`erro` | `texto` | Mostra a mensagem
### Manual de marca em PDF
{lo} A pessoa solta o PDF na conversa do Estúdio, na mesa ou na janela da marca. A janela abre preenchida, ela confere e salva. Nada é gravado antes disso.
@tab Passo | Onde roda | O que faz
Abrir e ler | Navegador, `www/app/js/estudio/manual.js` | Texto por página, cores escritas (HEX, RGB e, na falta deles, CMYK) e desenhadas, nome real das fontes, miniaturas. Usa o leitor da Mozilla (pdf.js 6.5.438), servido pelo próprio Hub e baixado só nessa hora. Código dentro do PDF fica desligado
Organizar | Servidor, `modules/marca-manual.js` | Uma chamada curta ao modelo: ordem das cores, fonte de título e de texto, tom, regras e o que evitar
Conferir | Servidor | Cor que não saiu do PDF é descartada. Regra só passa se a página citada fala daquilo. Se o modelo não responder, cores e fontes seguem valendo
Logo | Navegador | A pessoa escolhe a página, o recorte vem sugerido e o fundo é retirado
Guardar | Servidor | O PDF original fica em `ESTUDIO_DIR/manuais/<cliente>.pdf`, gravado direto no disco, até 60 MB
```
POST /api/estudio/manual/ler               { "cliente", "nome", "paginas", "texto": [ { "p", "t" } ],
                                             "cores": [ { "hex", "escrita", "peso", "p" } ], "fontes": [ { "nome", "uso", "parte" } ] }
  -> { "ok", "lido": { "cores", "fonte_titulo", "fonte_texto", "tom", "regras", "evitar", "logo_paginas", "ia" } }
POST /api/estudio/manual?cliente=ID&nome=…&paginas=N   corpo: o PDF. 415 se não for PDF, 413 se passar de 60 MB
GET  /api/estudio/manual?cliente=ID        baixa o PDF guardado. 404 se não há
```
A marca (`POST /api/estudio/marca`) ganhou `regras` e `evitar`, listas de frases. Quem não manda esses campos não apaga os que já existem. As regras entram no pedido ao modelo da mesa e na lista de material dos agentes.
Os limites do gateway já comportam o arquivo (100 MB). Se a pasta do Estúdio for para outro armazenamento, os manuais vão junto. São documentos de cliente: mesma regra de acesso das artes.
### Rotas de desenho
```
GET    /api/estudio/desenhos?cliente=NOME
POST   /api/estudio/desenhos              { "cliente": "...", "nome": "...", "doc": {...} }
GET    /api/estudio/desenhos/:id          ?resumo=1 devolve só a ficha, para saber se alguém mexeu
PUT    /api/estudio/desenhos/:id          { "doc": {...}, "versao": 7, "forcar": false, "nome": "...", "capa": "..." }
DELETE /api/estudio/desenhos/:id          quem criou ou administração. Vai para uma pasta de excluídos
GET    /api/estudio/desenhos/:id/versoes  e /versoes/:n
GET    /api/estudio/desenhos/:id/capa.jpg
GET, POST /api/estudio/ativos             imagens. DELETE /api/estudio/ativos/:id
```
### Duas pessoas no mesmo desenho
Quem salva manda a `versao` que abriu. Se outra pessoa salvou antes, o servidor responde **409** com `versao`, `por` e `em`, e a tela oferece as duas opções. `forcar: true` grava por cima e guarda a versão anterior.
O servidor guarda um ponto de volta a cada 5 minutos de edição, ou quando muda a pessoa. Mantém 40 por desenho.
### Limites
@tab O que | Limite
Desenho | 1,5 MB de dados, 80 artes, 160 camadas por arte
Imagem | 12 MB, em PNG, JPG ou WebP
Capa | 400 KB
### Onde fica
`/app/data/estudio`: desenhos, versões, imagens, marca de cada cliente, fichas e, quando a Oficina subir, os PNG e MP4 por 120 dias. **Só em disco.** Sem cópia do volume, perde-se tudo.
### Acesso
Toda rota confere se a pessoa tem o cliente do desenho. Fora da carteira, 403.

@sec oficina | Oficina | - | Oficina: artes e vídeos | Um serviço à parte que transforma JSON em PNG e MP4. Está pronto e ainda não foi publicado. {lo}
A IA descreve a peça em JSON. A Oficina desenha com navegador e monta vídeo com FFmpeg. Ela **não tem chave de IA, não acessa o banco e não tem internet**. Por isso é um contêiner separado.
### Contrato
```
POST   /trabalho        { "id": "...", "trabalho": {...}, "arquivos": [...] }     202
GET    /trabalho/:id    { "estado": "fila | fazendo | pronto | reprovado | erro | cancelado" }
GET    /arquivo/:id/:nome
DELETE /trabalho/:id
GET    /saude           a única sem chave
```
As outras rotas exigem o cabeçalho `x-oficina` com a chave. `reprovado` traz a lista de `defeitos`, por exemplo texto cortado, e o agente corrige.
### Limites
@tab O que | Valor
Processador e memória | 1,6 processador, 2,6 GB, 600 processos
Ao mesmo tempo | uma arte e um vídeo
Fila | em memória, 40 por tipo. Reiniciar a Oficina perde a fila
Vídeo | até 90 segundos
Corpo do pedido | 48 MB
Guarda | 2 horas na Oficina, 120 dias no Hub
Por pessoa | 40 artes e 14 vídeos por hora
Medido em máquina local: 4 artes em cerca de 3 segundos, vídeo com voz entre 48 e 95 segundos. O servidor tem 2 processadores e será mais lento.
### Como liga
O Hub só mostra as ferramentas de peça se `OFICINA_URL` e `OFICINA_CHAVE` existirem. Sem elas, tudo segue funcionando sem criar peças.
@cuidado Publique a Oficina **depois** do Hub. O script de publicação do Hub sozinho ainda não inclui o arquivo de composição da Oficina, então recriar o Hub apaga essas duas variáveis até o script da Oficina rodar de novo.

@sec n8n | Onde o n8n entra | - | Onde o n8n entra | Agenda e ligação com sistemas de fora. O raciocínio fica no Hub.
@tab Situação | Quem faz hoje
Rotinas antigas com disparo e aprovação | n8n. São 11, com 2 desligadas. O Hub cria a execução, chama o webhook e o n8n atualiza a linha em `routine_runs`
Agente Rufino, passagem de bastão e análise depois do check-in | n8n
Disparo automático depois de cada check-in | O Hub verifica a cada 5 minutos e chama o n8n
Todos os outros agentes | Hub, na conversa ou em fluxo
Carga de clientes, serviços, mídia, WhatsApp, NPS e metas | n8n e Pipefy, gravando no DADOS. Horários não estão no repositório {co}
### Proteção contra falha em série
Se todas as execuções dos últimos 3 dias falharam, e foram 3 ou mais, o Hub para de disparar sozinho. `N8N_DISJUNTOR=0` desliga essa proteção.
### Regra para o que vier
- Use o n8n para disparar na hora marcada, receber webhook e avisar no WhatsApp ou por e-mail.
- Não ponha nele instrução de agente, conta ou modelo de documento. Fica fora da revisão, dos testes e do Git.
- Para agendar um fluxo, o n8n só precisa chamar `POST /api/wf/jobs`.

@sec mcp | API e MCP | - | API e MCP para agentes de fora | A pessoa usa o Hub dentro do agente dela, com a permissão dela.
`/mcp` atende clientes como Claude, Codex, Cursor e OpenCode. `/api/v1` é a mesma coisa em REST. Os dois usam um **token pessoal** criado em Ajustes, com validade de até 365 dias (padrão 90) e até 10 ativos por pessoa. O servidor guarda só a impressão digital do token, em `/app/data/agentes/tokens.json`. Revogar vale na hora.
@tab Grupo | Ferramentas do MCP
Quem sou e carteira | `hub_quem_sou`, `hub_listar_clientes`, `hub_dossie_carteira`, `hub_ranking_risco`
Cliente | `hub_dados_cliente`, `hub_dossie_cliente`, `hub_checkins_cliente`, `hub_ler_planning`
Atas | `hub_listar_rituais`, `hub_listar_atas`, `hub_ler_ata`, `hub_criar_ata`, `hub_atualizar_ata`
Notas | `hub_acervo_listar`, `hub_acervo_ler`, `hub_acervo_salvar`
Métodos e mídia {lo} | `hub_metodos`, `hub_midia_cliente`
Públicas, sem token: `/api/v1/saude`, `/api/v1/guia` e `/api/v1/openapi.json`. O contrato completo está na aba API e MCP da [arquitetura anterior](../#api).
### Conectores que a pessoa liga
O caminho contrário também existe: a pessoa cadastra um MCP dela em Plugins e a conversa passa a usar. O segredo é cifrado antes de gravar, com `MCP_VAULT_KEY`, na tabela `pia_mcp_servers`. **Se essa chave mudar, todos precisam conectar de novo.**
