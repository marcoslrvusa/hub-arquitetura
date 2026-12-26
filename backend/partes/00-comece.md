<h1>O backend do HubIA, por inteiro</h1>
<p class="abertura">Este manual é para quem cuida dos dados, da infraestrutura e do backend. Ele diz como o sistema está hoje com o front novo, como o motor de IA roda por dentro, o que falta construir e quais decisões são suas. Foi escrito lendo o código e o servidor em 26/12/2026.</p>
@sec ler | Como ler | Comece aqui | Como ler este manual | Dez minutos dão a visão geral. O resto é consulta.
Leia nesta ordem: [o que falta e o que você decide](#resumo), [as perguntas que já surgiram](#perguntas), [o mapa do sistema](#mapa). Depois use a busca do índice, que procura em todos os capítulos: tabela, rota ou variável.
### O que cada etiqueta quer dizer
@tab Etiqueta | Significado
{ar} | Está em produção e foi conferido no código ou no servidor.
{lo} | O código existe e funciona em ambiente local. Ainda não foi para o servidor.
{pa} | Uma parte existe. O texto diz qual.
{fa} | Não existe. O que está escrito é o pedido, com rota e critério de pronto.
{co} | Só se confirma no banco, no n8n ou com quem opera. O texto diz como conferir.
{de} | Há mais de um caminho e a escolha é sua. O capítulo traz as opções e uma recomendação.
### Três regras do texto
- Quando algo é proposta, está escrito "proposta". Todo o resto descreve o que existe.
- Os nomes de tabelas, rotas e variáveis são os reais. Pode copiar e buscar no código.
- Esta página é pública. Endereços, credenciais e pontos de segurança a corrigir não estão aqui: vão em um **anexo de segurança entregue por fora**. Peça antes de mexer em acesso.
@nota A [arquitetura anterior](../) continua no ar para consulta do modelo de dados coluna a coluna. Onde as duas discordarem, vale esta.

@sec resumo | O que falta e o que você decide | - | O que falta e o que você decide | Tudo em uma tabela. Filtre pelo que interessa agora.
<div class="filtro" data-alvo="tabresumo" role="group" aria-label="Filtrar"><button type="button" data-v="" aria-pressed="true">Tudo</button><button type="button" data-v="falta" aria-pressed="false">Falta construir</button><button type="button" data-v="decisao" aria-pressed="false">Decisão sua</button><button type="button" data-v="corrigir" aria-pressed="false">Corrigir</button><button type="button" data-v="pronto" aria-pressed="false">Já funciona</button></div>
@tab#tabresumo Assunto | Estado | O que é | Onde ler
e:pronto >> Front novo | {ar} | Telas próprias, sem etapa de compilação. Fala com o backend só por HTTP. | [Front novo](#front)
e:pronto >> Banco único | {ar} | Um banco só para o Hub desde 25/12/2026. O outro virou fonte de consulta. | [Bancos](#bancos)
e:pronto >> Conversa com IA | {ar} | Motor próprio dentro do Hub, com ferramentas, aprovação e resposta ao vivo. | [Uma pergunta por dentro](#motor)
e:pronto >> Fluxos em segundo plano | {ar} | Trabalhos longos com pausa para revisão humana. | [Agentes e fluxos](#fluxos)
e:pronto >> API e MCP para agentes de fora | {ar} | Token pessoal, com a permissão de quem é dono do token. | [API e MCP](#mcp)
e:pronto >> 35 métodos (skills) dos agentes | {lo} | Um arquivo por método, usado na conversa, no fluxo e no MCP. | [Skills no servidor](#skills)
e:pronto >> Agentes que respondem na conversa | {lo} | Cada especialista com jeito próprio de pensar. Trabalho em segundo plano só quando a pessoa escolhe. | [Agentes e fluxos](#fluxos)
e:pronto >> Estúdio que decide quem faz | {lo} | Arte na mesa, vídeo, peça pronta e texto no mesmo pedido, com fotos reais do cliente. Lê o manual de marca em PDF. | [Estúdio](#estudio)
e:pronto >> Oficina de artes e vídeos | {lo} | Serviço à parte que transforma JSON em PNG e MP4. | [Oficina](#oficina)
e:corrigir >> Modelos de IA no gateway | {ar} | De seis nomes usados no código, só dois respondem com a chave do Hub. | [Modelos e gateway](#modelos)
e:corrigir >> Duas rotinas agendadas no servidor | {ar} | Rodam e falham todos os dias, por endereço e variável antigos. | [Rotinas](#rotinas)
e:corrigir >> Pequenos desencontros entre tela e servidor | {pa} | Ajustes curtos, com arquivo e campo. | [Correções pequenas](#ajustes)
e:falta >> B1. Anunciar recursos e o cliente da conversa | {fa} | Primeiro da fila e pequeno. | [B1](#b1)
e:falta >> B2. Conversa do projeto visível para o time | {fa} | Depende de onde a conversa vai morar. | [B2](#b2)
e:falta >> B3. Conversar com um agente específico | {pa} | Persona, métodos e autoria já funcionam. Falta filtrar ferramentas por agente. | [B3](#b3)
e:falta >> B5. Pasta do cliente | {fa} | Arquivos que pessoa e agente leem e escrevem. | [B5](#b5)
e:falta >> B6. Agente que trabalha dentro da pasta | {fa} | O item maior. | [B6](#b6)
e:falta >> B7. Bibliotecário de contexto | {fa} | Propõe o que entra no contexto. Uma pessoa aprova. | [B7](#b7)
e:falta >> B8. Rotinas com dia e horário | {fa} | Hoje só uma rotina tem agenda, e está desligada. | [B8](#b8)
e:falta >> B9. Conexões de IA e consumo | {fa} | A tela do pote de assinaturas. | [B9](#b9)
e:falta >> M1. WhatsApp como conversão no painel de tráfego | {pa} | A regra já existe em um módulo. Falta usar nas rotas do painel. | [M1](#m1)
e:falta >> M2. Meta pela API oficial | {fa} | Coletor diário. | [M2](#m2)
e:falta >> M3. Google Ads pela API oficial | {fa} | Coletor diário. Hoje o dado do Google é semanal. | [M3](#m3)
e:falta >> M4. Alterar conta de anúncio com aprovação | {fa} | Só depois de M2 e M3 estáveis. | [M4](#m4)
e:decisao >> Pote de assinaturas | {de} | Vários provedores, uma porta só. | [Pote](#pote)
e:decisao >> Onde a conversa mora | {de} | Arquivo em disco ou schema `chat`. | [D1](#d1)
e:decisao >> Um processo ou vários | {de} | Hoje muita coisa vive na memória de um processo. | [D2](#d2)
e:decisao >> Quem calcula as métricas | {de} | Banco, coletor ou código. | [D3](#d3)
e:decisao >> Onde roda o coletor de mídia | {de} | Serviço próprio, n8n ou conector pago. | [D4](#d4)
e:decisao >> Onde mora a pasta do cliente | {de} | Volume, Git ou Storage. | [D5](#d5)
e:decisao >> Permissão no banco | {de} | As regras existem no banco e ainda não são usadas pelo servidor. | [D6](#d6)
e:decisao >> Cópia de segurança e plano do banco | {de} | Plano gratuito, 500 MB, sem cópia automática. | [D7](#d7)
e:decisao >> Quem dispara as agendas | {de} | Hub, n8n ou `pg_cron`. | [D8](#d8)
e:decisao >> Publicação e segredos | {de} | Hoje é um script na máquina de quem publica. | [D9](#d9)
e:decisao >> Versão das skills | {de} | Git, com ou sem publicação separada. | [D10](#d10)
e:decisao >> Retenção e exclusão | {de} | Prazos definidos e quase todos desligados. | [D11](#d11)
e:decisao >> Entrega é da pessoa ou do cliente | {de} | Muda quem enxerga o arquivo. | [D12](#d12)
e:decisao >> Carteira aberta ou fechada | {de} | Quem enxerga qual cliente. | [D13](#d13)

@sec perguntas | Perguntas que já surgiram | - | Perguntas que já surgiram | Resposta curta primeiro, caminho para o detalhe depois.
@q Qual banco está valendo agora?
O **MEMORIA**, projeto Supabase onde moram os schemas novos do Hub. A chave `HUB_BANCO_UNICO=1` está ligada em produção desde 25/12/2026. O outro projeto, o **DADOS**, continua no ar e o Hub só lê dele, com três exceções. A lista exata, tabela por tabela, está em [Bancos](#bancos).
@fq
@q Então existe um banco antigo? Posso desligar?
Existe e não pode desligar ainda. O DADOS é alimentado pelo n8n e pelo Pipefy com clientes, serviços, mídia, WhatsApp, NPS e metas. O Hub ainda lê mais de 70 relações dele. Só dá para desligar depois que esses escritores passarem a gravar no MEMORIA. A lista do que falta está em [Carga e pendências](#carga).
@fq
@q O mapeamento do banco antigo para o novo já foi feito?
Sim. Está em `db/mapa.js`, gera as views de compatibilidade e a carga. São 97 views com os nomes e colunas antigos e 29 tabelas espelho, para o código não precisar mudar de uma vez. Ver [Bancos](#bancos).
@fq
@q Posso rodar a carga completa de novo?
**Não.** Já rodou e foi conferida. Desde 23/12/2026 há gente editando direto no MEMORIA, e uma nova carga completa apagaria essas edições. Se precisar trazer algo, traga só a relação: `node etl/migrar.js --so=nome --dry-run` primeiro.
@fq
@q Usuários, acessos e permissões estão nesse banco?
Em parte. A pessoa entra por um serviço de login separado, que guarda o cadastro dele em arquivo. Perfil, papel e carteira são lidos das tabelas `app_perfis`, `DBPessoas`, `atribuicao_clientes` e `service_product_pessoas`, que ainda vêm do DADOS. O modelo novo (`core.pessoa`, `core.atribuicao`) está pronto e carregado, mas a decisão de acesso ainda não usa ele. Passo a passo em [Do login à permissão](#acesso).
@fq
@q O Hub é feito em quê?
Node 20 puro, sem framework, sem `package.json` e sem etapa de compilação. Um processo só, na porta 8080. O front são módulos JavaScript servidos como arquivo. Banco Supabase por REST. IA por um gateway LiteLLM. Ver [Mapa](#mapa).
@fq
@q O OpenCode é o motor da conversa?
Não mais. O chat do front novo usa um motor próprio (`assistente.js`), que fala direto com o LiteLLM. O OpenCode atende só o chat antigo, que continua no ar como reserva. Ver [as duas gerações](#skills).
@fq
@q Onde ficam as conversas?
Em arquivos JSON, um por conversa, em uma pasta por pessoa dentro do volume do Hub: `/app/data/assistente`. **Não estão no banco.** O schema `chat` existe e guarda só o histórico do chat antigo e a intranet. Mudar isso é a [decisão D1](#d1).
@fq
@q O que são as skills e onde eu instalo?
São arquivos de texto que ensinam um método de trabalho. As que valem para os agentes do front novo ficam em `modules/skills/<nome>/SKILL.md`. Instalar é criar a pasta com o arquivo. Vale em até 15 segundos, sem reiniciar. Há outra pasta de skills, usada só pelo chat antigo. A diferença está em [Skills no servidor](#skills).
@fq
@q O que o n8n faz hoje?
Dispara rotinas antigas e liga o Hub a sistemas de fora. Um só agente ainda pensa dentro do n8n. Todos os outros pensam no Hub. Ver [Onde o n8n entra](#n8n).
@fq
@q O que acontece se eu reiniciar o Hub?
A pessoa que está recebendo uma resposta perde o resto dela, e a parte pronta fica salva. Um fluxo em andamento vira `interrompido` e a pessoa retoma do ponto em que parou. Pedidos de aprovação pendentes caem. Nada do que já estava gravado se perde. Ver [Estado em disco](#disco).
@fq
@q Posso rodar duas cópias do Hub?
Hoje não. Conversas em andamento, limites e filas vivem na memória de um processo, e as rotinas internas rodariam em dobro. O que precisa mudar antes está na [decisão D2](#d2).
@fq
@q As métricas já vêm calculadas do banco?
Algumas. A maior parte dos painéis é calculada no código a cada pedido, com memória curta de 1 a 10 minutos. A lista do que vem pronto e do que não vem está em [Métricas](#metricas), e quem deveria calcular é a [decisão D3](#d3).
@fq
@q Como testo sem estragar a produção?
Os testes do painel rodam na sua máquina com `node --test`. Os do banco rodam em um Postgres simulado, sem conexão. Um conjunto antigo de testes roda dentro da produção: não use. Ver [Publicar, voltar e testar](#publicar).
@fq
@q O que eu não posso quebrar?
Seis coisas: o formato do fluxo de respostas, os nomes das tabelas e colunas que o Hub lê, a origem da identidade, o formato de erro, a regra de que ação que escreve pede aprovação e a página antiga, que ainda aparece embutida em algumas telas. Detalhe em [O que não quebrar](#naoquebrar).
@fq
