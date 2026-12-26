@sec naoquebrar | O que não quebrar | O que falta | O que não quebrar | Seis contratos. Dentro deles, mude o que quiser.
@passos
* O fluxo de resposta do chat :: Campos do pedido e nomes dos eventos em [Contrato do fluxo](#stream). Evento novo pode entrar. Evento existente não muda de nome nem de sentido.
* Nomes de tabelas e colunas que o Hub lê :: Conversa, check-in, agentes, MCP e painel de tráfego leem do mesmo lugar. Troque quem grava, não o nome.
* De onde vem a identidade :: Sempre do gateway. Nunca do corpo do pedido, nem de um campo que a tela mande.
* Formato de erro :: JSON com `{ "error": "frase em português" }` e o status certo. 403 para cliente fora da carteira. No modo "ver como", nada grava.
* Aprovação :: Toda ação que grava em outro sistema pede confirmação da pessoa. Agente não cria nem altera tarefa no Ekyte por conta própria.
* A página antiga :: `/index.html` continua no ar e as telas embutidas dependem das funções globais dela.

### Como entregar sem combinar data
A tela só mostra o que vier ligado em `recursos`. Você publica uma rota, testa, liga a chave dela e a tela aparece. Se precisar mudar um formato deste capítulo, avise antes: o front consome exatamente o que está aqui.
### Regras de toda rota nova
- Confere a carteira no servidor, com `podeAcessarCliente()`.
- Arquivo `.js` novo na raiz entra no `Dockerfile`. Em `modules/` não precisa, mas exige reinício.
- Nenhum modelo gratuito.
- Teste junto, em `test/`.

@sec b1 | B1. Recursos e cliente da conversa | - | B1. Anunciar recursos e devolver o cliente da conversa | {fa} Pequeno. É o primeiro porque destrava os outros.
```
GET /api/assistente/info        acrescentar:
  "recursos": { "compartilhado": false, "agentes": false, "pasta": false, "motor": false,
                "contexto": false, "rotinas": false, "conexoes": false }

GET /api/assistente/conversas   acrescentar em cada item:
  "cliente": "Nome do cliente"      // "" quando não houver
```
@dl
Onde mexer :: `resumoConv()` em `assistente.js` monta cada item da lista e hoje não inclui o cliente. A rota `/info` está no mesmo arquivo.
Regras :: Recriar uma vez o índice das conversas antigas, senão elas ficam sem o campo. Pergunta que chega com cliente em conversa sem cliente grava o nome.
Hoje a tela contorna assim :: Usa o campo `grupo` com o nome do cliente. O servidor corta `grupo` em 40 caracteres, então nome maior não casa.
Depende de :: Nada.
Pronto quando :: A lista traz `cliente` em conversa nova e antiga, e `info` traz `recursos`.

@sec b2 | B2. Conversa do time | - | B2. Conversa do projeto é do time | {fa} Quem tem o cliente vê as conversas dos colegas sobre ele.
```
GET  /api/assistente/conversas?cliente=NOME
     { "conversas": [ { "id", "titulo", "cliente", "dono", "atualizada", "minha": false } ] }
GET  /api/assistente/conversas/:id            só leitura se não for minha
POST /api/assistente/conversas/:id/copiar     { "id": "conversa nova, minha" }
```
@dl
Regras :: Conversa sem cliente continua privada. Conversa criada antes da mudança continua privada: quem escreveu não contava que outras pessoas lessem. Fora da carteira, 403. Só quem criou edita, renomeia ou apaga.
Depende de :: [D1](#d1). Hoje cada conversa está na pasta de uma pessoa, e listar por cliente obrigaria a abrir a pasta de todas.
Liga :: `recursos.compartilhado`
Pronto quando :: Duas pessoas com o mesmo cliente veem a conversa uma da outra, e a cópia segue sem alterar a original.

@sec b3 | B3. Conversar com um agente | - | B3. Conversar com um agente específico | {pa} O essencial funciona. Falta o acabamento do servidor.
@tab Parte | Estado
A tela escolhe o agente e a função e manda `agente` e `skill` | {ar}
O agente continua o mesmo nas mensagens seguintes e quando a conversa é reaberta | {ar}
O motor troca a persona (`modules/perfis.js`) e carrega o método inteiro | {ar}
O evento `inicio` e a mensagem gravada dizem qual agente respondeu | {ar}
Id desconhecido responde 400 | {fa} Hoje é ignorado e quem responde é a Sofia
Só as ferramentas daquele agente | {fa} Todas ficam disponíveis para todos
Pronto quando: id desconhecido dá erro claro, e um agente de copy não recebe ferramentas de tráfego.
Onde mexer: `rodarTurno()` em `assistente.js` monta a lista de ferramentas. O lugar natural da regra é um campo `ferramentas` em cada perfil.
@nota O antigo item B4, uma lista de comandos com barra, foi resolvido de outro jeito: a tela lê os métodos em `info.habilidades` e envia `skill`. Não precisa construir.

@sec b5 | B5. Pasta do cliente | - | B5. Pasta do cliente | {fa} Cada cliente vira um projeto com arquivos que pessoa e agente leem e escrevem.
```
GET  /api/projetos/arquivos?cliente=NOME
     { "arquivos": [ { "caminho": "cliente.md", "tipo": "arquivo", "tamanho": 1280, "atualizado": "...", "por": "agente" } ] }
GET  /api/projetos/arquivo?cliente=NOME&caminho=cliente.md
     { "caminho", "conteudo", "atualizado", "por" }
PUT  /api/projetos/arquivo?cliente=NOME&caminho=cliente.md
     { "conteudo": "...", "base": "o atualizado que foi lido" }      409 se mudou nesse meio tempo
POST /api/projetos/arquivo?cliente=NOME   { "caminho": "entradas/briefing.pdf", "base64": "..." }
POST /api/projetos/pasta?cliente=NOME     { "caminho": "entregas/2026-12" }
```
@dl
Arquivos iniciais :: `cliente.md` (quem é, contrato), `STATUS.md` (situação e próximos passos), `DECISOES.md` e `MAPA.md` (o que há em cada pasta). Preenchidos com o que o Hub já tem: cadastro, check-ins, notas e memória.
Pastas :: `contexto/`, `entradas/` (o que a pessoa envia, o agente não altera) e `entregas/`.
Regras :: Só quem tem o cliente. Recusar caminho com `..`, absoluto ou atalho (link simbólico). Até 1 MB por arquivo de texto.
Depende de :: [D5](#d5), onde a pasta mora.
Liga :: `recursos.pasta`. A tela do painel de arquivos ainda vai ser feita no front.
Pronto quando :: Listar, ler e salvar funcionam dentro da carteira e dão 403 fora dela.

@sec b6 | B6. Agente dentro da pasta | - | B6. O agente trabalha dentro da pasta | {fa} O item maior. O agente lê e escreve arquivos do cliente, em vez de só chamar um modelo.
Sem rota nova de conversa: o mesmo `POST /turno` e os mesmos eventos. Cada leitura ou escrita aparece como `passo`, e escrever pede `aprovacao`. Dois campos novos:
```
POST /turno    "execucao": "auto | <nome do executor>"
GET  /info     "execucoes": [ só os disponíveis para esta pessoa ]
```
@dl
Dois jeitos de construir :: **Ferramentas no motor atual:** acrescentar ler, listar, buscar e escrever arquivo às ferramentas. Pequeno, funciona com qualquer modelo. // **Executor separado:** o trabalho roda em um agente de terminal, em um contêiner ou na máquina da pessoa. Maior, e é o que permite usar assinatura por pessoa. Desenho no [capítulo do pote](#pote).
Recomendação :: Começar pelas ferramentas no motor atual. O executor entra depois, sem mudar a tela.
Regras :: Uma pasta por cliente. O agente não enxerga a de outro. Sem acesso a terminal livre, credencial ou rede interna.
Depende de :: [B5](#b5).
Liga :: `recursos.motor`
Pronto quando :: Perguntar o que foi decidido no último check-in mostra um passo de leitura do arquivo, e a resposta se apoia nele.

@sec b7 | B7. Bibliotecário de contexto | - | B7. Bibliotecário de contexto | {fa} Lê reuniões e arquivos novos e propõe o que entra no contexto. Uma pessoa aprova.
```
GET  /api/projetos/propostas?cliente=NOME
     { "propostas": [ { "id", "arquivo": "STATUS.md", "trecho": "...", "fonte": "check-in de 20/12", "criada" } ] }
POST /api/projetos/propostas/:id   { "decisao": "aprovar | reprovar", "texto": "editado, opcional", "motivo": "opcional" }
```
@dl
O que reaproveitar :: A memória por cliente (`/api/memoria/cliente`) e o jeito como a revisão de fluxo vira lição.
Regras :: Toda proposta tem fonte. Sem aprovação, o arquivo não muda. Motivo de recusa volta como lição.
Depende de :: [B5](#b5).
Pronto quando :: Um check-in novo gera propostas, aprovar muda o arquivo e recusar não.

@sec b8 | B8. Rotinas com horário | - | B8. Rotinas com dia e horário | {fa} A pessoa cria um agente programado pela tela.
```
GET    /api/rotinas/agendadas
POST   /api/rotinas/agendadas   { "nome", "briefing", "agente", "cliente", "dia": "segunda", "hora": "07:30", "entrega" }
PATCH  /api/rotinas/agendadas/:id   { "ativa": false }
DELETE /api/rotinas/agendadas/:id
```
@dl
O que já existe :: As tabelas `ops.agendamento` e `ops.agenda_rotina`. O motor de fluxos, que só precisa ser chamado. A agenda da Sentinela, que é um exemplo pronto com trava para não rodar duas vezes.
Regras :: Horário de São Paulo. A rotina usa a carteira de quem criou, conferida **na hora de rodar**. Não grava no Ekyte. Pessoa desligada para as rotinas dela.
Depende de :: [D8](#d8), quem dispara.
Liga :: `recursos.rotinas`
Pronto quando :: Uma rotina criada pela tela roda no horário, uma vez só, e o resultado aparece na caixa de entrada.

@sec b9 | B9. Conexões de IA e consumo | - | B9. Conexões de IA e consumo | {fa} A tela do pote: que fontes existem, em que ordem, quanto já foi usado.
```
GET    /api/conexoes-ia
       { "conexoes": [ { "id", "escopo": "empresa | minha", "area", "provedor", "tipo",
                         "rotulo", "estado": "ativa | limite | pausada | erro", "ordem", "volta_em" } ] }
POST   /api/conexoes-ia        { "escopo", "provedor", "tipo", "rotulo", "chave": "só para tipo chave" }
PATCH  /api/conexoes-ia/:id    { "area", "ordem", "pausada" }
DELETE /api/conexoes-ia/:id
GET    /api/conexoes-ia/uso
       { "semana": { "tokens", "custo", "limite" }, "mes": { "tokens", "custo", "mensagens" }, "por_area": [], "por_agente": [] }
```
@dl
Áreas de uso :: `conversa`, `fluxos`, `estudio`, `imagens`, `bibliotecario`, `rotinas`, `auxiliares`.
Regras :: A chave nunca volta em resposta nem aparece em log. Fonte da empresa só a administração mexe. Fonte pessoal atende só a própria pessoa.
Por que não `/api/ia` :: Esse prefixo já é de outro módulo do Hub.
Depende de :: [D14](#pote).
Liga :: `recursos.conexoes`. A tela ainda vai ser feita no front.
Pronto quando :: Conectar, ordenar por área, pausar e remover funcionam, a troca para a reserva acontece no limite e o consumo aparece por pessoa.

@sec m1 | M1. WhatsApp como conversão | - | M1. WhatsApp como conversão no painel de tráfego | {pa} A regra existe. Falta usar no painel.
Campanha de mensagem gera conversa, não lead. Hoje o painel soma a coluna `resultados` sem olhar o que ela significa, e o número não bate com o da conversa e do check-in.
@dl
Onde mexer :: As rotas `/api/gt/performance` e `/api/gt/criativos`. Usar `tipoDe()` e `objetivoDe()` de `modules/midia.js`.
Regra :: Cada campanha conta pelo próprio objetivo: compra, lead, conversa ou contato. Alcance, clique e visita não são conversão.
Depende de :: Nada. O módulo de mídia já está no ar.
Pronto quando :: A mesma conta e o mesmo período dão o mesmo número no painel, no check-in e na conversa.

@sec m2 | M2. Meta pela API oficial | - | M2. Meta pela API oficial | {fa} Um coletor diário que grava nas tabelas que já existem.
@passos
* Acesso :: App próprio com `ads_read` em acesso avançado, que é o exigido para ler conta de cliente. Usuário de sistema do Gerenciador de Negócios, nunca o acesso pessoal de alguém.
* Nível de produção :: A Meta pede pelo menos 500 chamadas com sucesso em 15 dias e menos de 15% de erro. Comece cedo: isso leva tempo de calendário.
* Pedido :: Enviar `use_unified_attribution_setting=true`. Sem isso os números não batem com o Gerenciador de Anúncios.
* Releitura :: Reler os últimos 28 dias todo dia. A Meta ainda corrige valores nesse prazo.
* Ritmo :: Conta grande vai por relatório assíncrono. Ler o cabeçalho `x-fb-ads-insights-throttle` e desacelerar antes do bloqueio.

@dl
O que o Hub lê :: `f_gerenciador_meta`, por anúncio e dia: `account_id`, `campaign_id`, `ad_id`, `data_semana` (o dia), `custo`, `impressoes`, `inline_link_clicks`, `leads`, `resultados`, `resultado_indicador`, `messaging_conversations_started`, `omni_purchase`, `value_omni_purchase`, `video_6s`.
Regra :: Não mude nomes. Rode em paralelo com a carga atual por duas semanas e compare conta a conta antes de trocar.
Depende de :: [D4](#d4).
Pronto quando :: Por duas semanas, custo e conversões por dia batem com o Gerenciador de Anúncios em 10 contas de objetivos diferentes.
Referências: [regras de acesso](https://developers.facebook.com/docs/marketing-api/get-started/authorization) e [boas práticas de leitura](https://developers.facebook.com/docs/marketing-api/insights/best-practices).

@sec m3 | M3. Google Ads pela API oficial | - | M3. Google Ads pela API oficial | {fa} Traz o dia, que hoje não existe.
@passos
* Acesso mudou :: Desde 09/09/2026 o acesso pertence ao projeto no Google Cloud. O token de desenvolvedor foi aposentado.
* Nível :: Projeto novo nasce no nível de teste, que só lê conta de teste. Peça o nível básico: 15 mil operações por dia, com verificação de marca.
* Conta :: Conta de serviço ou OAuth ligado à conta administradora, com o id dela em `login-customer-id`.
* Dado :: Trazer por `segments.date`. Valor vem em micros: divida por 1.000.000.
* Releitura :: Últimos 30 dias, todo dia. Conversão entra com atraso.

@dl
O que o Hub lê :: `v_google_campanha_semanal`, `v_google_search_term_semanal` e `v_google_keyword_semanal`. Mantenha as três como visões por cima do dado diário.
Depende de :: [D4](#d4).
Pronto quando :: As visões semanais dão o mesmo valor de hoje e existe a linha diária por campanha.
Referências: [mudança do token](https://developers.google.com/google-ads/api/docs/api-policy/developer-token) e [níveis de acesso](https://developers.google.com/google-ads/api/docs/api-policy/access-levels).

@sec m4 | M4. Alterar conta de anúncio | - | M4. Alterar conta de anúncio com aprovação | {fa} Só depois de M2 e M3 estáveis.
Hoje o copiloto do painel apenas **registra o pedido**, com o estado `aguardando-execucao`. Nada é alterado na Meta nem no Google.
@dl
Caminho :: O agente propõe, a pessoa aprova vendo o antes e o depois, o servidor executa e grava quem aprovou.
Regras :: Mudança de verba com teto por ação, por exemplo 20%. Anúncio novo sempre sobe pausado. Repetição automática nunca em ação que grava: use uma chave única por ação.
Depende de :: [M2](#m2), [M3](#m3) e permissão de escrita nos dois provedores.
Pronto quando :: Toda alteração tem autoria, valor anterior, valor novo e como desfazer.

@sec ajustes | Correções pequenas | - | Correções pequenas de contrato | Desencontros achados na leitura do código. Curtos e independentes. Os que eram do front já foram corrigidos.
@tab O que acontece | Causa | De quem é
PDF gerado pelo chat corta em 12 mil caracteres, sem avisar | Limite fixo no conversor do servidor | backend
Dois anexos grandes dão erro 413 | A tela aceita 9 MB por arquivo e o servidor aceita 14 MB no total, já convertido | backend decide o teto
Nota do chat ou nome mudado durante uma resposta se perde | A gravação do fim da resposta escreve por cima | backend
Imagem anexada só é vista na pergunta em que chegou | O histórico não reenvia a imagem | backend
Busca na web recusa texto com número de 11 ou 14 dígitos | Proteção contra CPF e CNPJ, larga demais | backend
Entregas do projeto só mostram as próprias | `/api/entregas` devolve as da pessoa. Ver [D12](#d12) | backend
Fluxo pode passar do tempo no segundo modelo | A etapa tem 5 minutos e cada modelo pode levar 4. A chamada vencida não é cancelada e pode rodar em dobro | backend
