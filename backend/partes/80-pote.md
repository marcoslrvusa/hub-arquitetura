@sec pote | D14. O pote de assinaturas | - | D14. O pote de assinaturas | {de} Várias fontes de IA, de vários provedores, atrás de uma porta só. Este capítulo traz os caminhos e o desenho.
A ideia: o Hub não depende de uma conta nem de um provedor. Ele pede "um modelo forte para um fluxo desta pessoa" e o pote decide de onde sai. Quando uma fonte acaba, entra a próxima, e quem está usando não percebe.
### O pote em termos técnicos
São cinco peças. As três primeiras dão resultado sozinhas.
@tab Peça | O que faz | Onde mora
Cadastro | Lista as fontes: provedor, tipo, de quem é, para que serve, em que ordem | Tabela no banco
Escolha | Decide qual fonte atende este pedido | LiteLLM, por apelido e regra
Medição | Quem usou, quanto, de qual fonte, em que área | LiteLLM grava. O Hub lê e mostra
Teto | Para antes de estourar: por pessoa, por área e por fonte | Chaves virtuais do LiteLLM
Reserva | O que entra quando a fonte falha ou acaba | Fila de reserva do LiteLLM
O motor do Hub **não muda**. Ele continua chamando um endereço com um apelido. É isso que protege o que já funciona.
### Os caminhos
<figure><svg viewBox="0 0 1040 470" role="img" aria-label="Três caminhos do pote. No primeiro, conversa e fluxos do Hub pedem um apelido ao LiteLLM, que escolhe entre chaves de vários provedores. No segundo, a pessoa usa o próprio aplicativo com a própria assinatura e lê o Hub pelo MCP. No terceiro, o Hub manda o trabalho a um executor da pessoa, com o login dela."><defs><marker id="seta2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#6B7176"/></marker></defs><g fill="none" stroke="#6B7176" stroke-width="1.5"><path d="M250 80H336" marker-end="url(#seta2)"/><path d="M560 80H606V45H656" marker-end="url(#seta2)"/><path d="M560 80H656" marker-end="url(#seta2)"/><path d="M560 80H606V115H656" marker-end="url(#seta2)"/><path d="M340 235H254" marker-end="url(#seta2)"/><path d="M560 235H656" marker-end="url(#seta2)"/><path d="M250 385H336" marker-end="url(#seta2)"/><path d="M560 385H656" marker-end="url(#seta2)"/></g><g fill="#fff" stroke="#1E2124" stroke-width="1.4"><rect x="340" y="42" width="220" height="76" rx="8"/><rect x="340" y="197" width="220" height="76" rx="8"/><rect x="340" y="347" width="220" height="76" rx="8" stroke-dasharray="6 5"/><rect x="660" y="26" width="350" height="34" rx="6"/><rect x="660" y="66" width="350" height="34" rx="6"/><rect x="660" y="106" width="350" height="34" rx="6"/><rect x="660" y="197" width="350" height="76" rx="8"/><rect x="660" y="347" width="350" height="76" rx="8"/></g><g fill="#FDECEC" stroke="#E50914" stroke-width="1.8"><rect x="30" y="42" width="220" height="76" rx="8"/><rect x="30" y="197" width="220" height="76" rx="8"/><rect x="30" y="347" width="220" height="76" rx="8"/></g><g stroke="#E3E3E3"><path d="M20 158H1020"/><path d="M20 310H1020"/></g><g fill="#1E2124" font-size="15.5" font-weight="600"><text x="48" y="74">HubIA</text><text x="48" y="229">HubIA, pelo /mcp</text><text x="48" y="379">HubIA, fila de trabalhos</text><text x="358" y="74">LiteLLM</text><text x="358" y="229">Aplicativo da pessoa</text><text x="358" y="379">Executor da pessoa</text><text x="678" y="229">Assinatura dela</text><text x="678" y="379">Assinatura dela</text></g><g fill="#43484C" font-size="13.5"><text x="48" y="98">conversa e fluxos</text><text x="48" y="253">dados, métodos, permissão</text><text x="48" y="403">mesmos eventos na tela</text><text x="358" y="98">apelido, teto e reserva</text><text x="358" y="253">Claude, Codex, OpenCode</text><text x="358" y="403">agente de terminal dela</text><text x="678" y="48">chave do provedor A</text><text x="678" y="88">chave do provedor B</text><text x="678" y="128">chave ou crédito do provedor C</text><text x="678" y="253">o consumo sai do assento, não do Hub</text><text x="678" y="403">a credencial nunca chega ao Hub</text></g></svg><figcaption>De cima para baixo: 1, chaves no gateway. 2, assento por pessoa. 3, executor por pessoa. O tracejado ainda não existe.</figcaption></figure>
@tab Caminho | Serve para | Estado | Esforço | Mede consumo?
**1. Chaves no gateway.** Várias chaves de API, de um ou mais provedores, no mesmo apelido | Conversa, fluxos, estúdio, rotinas. Tudo que roda no servidor | {pa} há uma chave só | pequeno | sim, por pessoa e área
**2. Assento por pessoa.** Cada pessoa usa o próprio aplicativo, conectado ao Hub pelo `/mcp` | Quem usa muito: análise longa, código, documento | {ar} o `/mcp` já funciona | quase nenhum | o provedor mede. O Hub vê só as chamadas ao `/mcp`
**3. Executor por pessoa.** O Hub manda o trabalho a um agente de terminal da própria pessoa | Fluxo pesado dentro do Hub, usando a assinatura de quem pediu | {fa} | grande | o executor informa
**4. Conta ligada no gateway.** O LiteLLM aceita login de alguns planos, como GitHub Copilot e ChatGPT | Desenvolvimento e teste | {fa} | médio | parcial
**Recomendação:** 1 como base, 2 para quem usa muito desde já, 3 só quando B6 for decidido. O 4 é útil para experimentar, não para sustentar o Hub.
@nota **Uma nota sobre regras de uso.** Cada provedor diz de um jeito onde a assinatura dele pode ser usada. A tabela abaixo traz o que está escrito, com o link. Duas regras simples evitam surpresa: uma assinatura atende só a própria pessoa dona, e o desenho deixa trocar uma fonte sem trocar o motor.

### Provedor por provedor
Lido nas páginas oficiais em 26/12/2026. Preço e regra mudam: confira o link antes de contratar.
@tab Provedor | O que tem | No servidor do Hub (caminho 1) | Com a pessoa (caminhos 2 e 3)
OpenAI, Codex | Assentos com ChatGPT, créditos do espaço de trabalho e chave de API | Chave de API: é o que a [página de autenticação](https://learn.chatgpt.com/docs/auth) indica para automação. No plano Enterprise há também um token de acesso para execuções sem pessoa ([detalhe](https://learn.chatgpt.com/docs/auth/ci-cd-auth)) | Login da pessoa no Codex. Credencial não pode ser dividida entre pessoas ([termos](https://openai.com/policies/services-agreement/))
Anthropic, Claude | Assentos Team, chave de API e crédito de API incluído no plano de equipe | Chave de API. O [crédito do plano](https://platform.claude.com/docs/en/about-claude/api-credits-for-subscribers) também vira chave: US$ 20 por assento padrão ao mês, com teto por empresa | Login da pessoa no Claude, com o conector do Hub. Aplicação de terceiros não pode guardar nem intermediar esse login ([regra](https://code.claude.com/docs/en/legal-and-compliance))
Google, Gemini | Chave da API Gemini ou Vertex AI | Chave de API | Assinatura não pode ser usada por software de terceiros ([termos](https://geminicli.com/docs/resources/tos-privacy/))
OpenCode Go | Plano fixo com chave: US$ 10, US$ 40 ou US$ 20 por integrante ao mês | A página descreve o uso em agentes de código. Não trata de servidor próprio ([página](https://opencode.ai/docs/go/)) | Serve bem: é a chave do agente de terminal
OpenCode Zen | Pago por uso, com chave | Aceita chamada direta aos modelos ([página](https://opencode.ai/docs/zen/)) | Serve
OpenRouter | Pago por uso, muitos modelos em uma chave | Já é a fonte dos modelos rápidos do Hub | Serve
Z.ai, GLM Coding Plan | Assinatura com cota de 5 horas e semanal | Restrito às ferramentas listadas. Sistema próprio pede acordo escrito ([termos](https://docs.z.ai/legal-agreement/subscription-terms)). A API paga por uso é outro produto | Nas ferramentas listadas, entre elas Claude Code, Codex e OpenCode
Kimi Code | Assinatura com até 5 chaves | A própria página manda produto para a plataforma paga por uso ([página](https://www.kimi.com/code/docs/en/)) | Ferramentas de desenvolvimento de terceiros
MiniMax, M Plan | Assinatura com chave própria | Descrito como uso individual e interativo. Para produção, indica o pago por uso ([perguntas](https://platform.minimax.io/docs/coding-plan/faq)) | Ferramentas compatíveis com OpenAI ou Anthropic
GitHub Copilot | Assento por pessoa | O LiteLLM documenta login por pessoa e por aplicativo ([documentação](https://docs.litellm.ai/docs/providers/github_copilot)). As páginas do GitHub que lemos não tratam desse uso {co} | Login da pessoa
### Caminho 1 em detalhe: o gateway
**Várias fontes no mesmo apelido.** Dois registros com o mesmo `model_name` viram um pote: o LiteLLM distribui entre eles e afasta por um tempo o que falhar.
```
# Exemplo. Ajuste nomes, valores e chaves antes de usar.
model_list:
  - model_name: hub-forte                       # o apelido que o Hub usa
    litellm_params:
      model: anthropic/claude-opus-5-6
      api_key: os.environ/CHAVE_FORTE_A
      max_budget: 100                           # teto desta fonte, em dólar
      budget_duration: 30d
  - model_name: hub-forte                       # mesma porta, outra fonte
    litellm_params:
      model: openai/<modelo forte do outro provedor>
      api_key: os.environ/CHAVE_FORTE_B
      max_budget: 100
      budget_duration: 30d
  - model_name: hub-padrao
    litellm_params:
      model: openrouter/<modelo rápido de hoje>
      api_key: os.environ/CHAVE_PADRAO
      input_cost_per_token: 0.0000003           # sem preço cadastrado, o teto em dólar não conta
      output_cost_per_token: 0.0000012

router_settings:
  routing_strategy: simple-shuffle              # a recomendada para produção na documentação
  optional_pre_call_checks: ["session_affinity"]
  deployment_affinity_ttl_seconds: 3600
  allowed_fails: 3
  cooldown_time: 60
  fallbacks: [{ "hub-forte": ["hub-padrao"] }]

litellm_settings:
  drop_params: true                             # descarta campo que o modelo não aceita
  num_retries: 1
```
@tab Ponto | Por que importa
**Mesma conta na mesma conversa** | `session_affinity` mantém a conversa na mesma fonte. Sem isso, cada passo pode cair em outra, e o desconto da parte repetida se perde. O Hub precisa mandar o id da conversa em `metadata.session_id` ou no cabeçalho `x-litellm-session-id`
**Misturar provedores no mesmo apelido** | Bom para conversa simples. Em fluxo com ferramentas, prefira um provedor no apelido e o outro na reserva: eles chamam ferramenta de jeitos um pouco diferentes
**Preço cadastrado** | No gateway de hoje, os modelos rápidos aparecem **sem preço**. Enquanto for assim, o gasto deles pode ficar zero e o teto em dólar não dispara. Cadastre o preço ou use limite por minuto
**Versão** | Instalada: 1.106.0, por etiqueta móvel. Os exemplos vêm da documentação atual. Fixe a versão e teste `session_affinity` nela antes {co}
**Sem Redis** | Com um gateway só, afastamento e afinidade ficam na memória dele e funcionam. Ao reiniciar, zeram. Com dois gateways, Redis passa a ser obrigatório para dividir contagem e afinidade
**Repetição automática** | Vale para a chamada ao modelo. A ferramenta que grava é executada pelo Hub, uma vez, depois da aprovação
Documentação usada: [roteamento](https://docs.litellm.ai/docs/routing), [orçamento por fonte](https://docs.litellm.ai/docs/proxy/provider_budget_routing), [chaves virtuais](https://docs.litellm.ai/docs/proxy/virtual_keys) e [assinaturas](https://docs.litellm.ai/docs/subscriptions).
#### Uma chave virtual por uso
```
POST /key/generate
{ "key_alias": "hub-fluxos", "models": ["hub-padrao", "hub-forte"],
  "max_budget": 100, "budget_duration": "30d", "rpm_limit": 60, "max_parallel_requests": 4 }
```
Crie quatro: `hub-conversa`, `hub-fluxos`, `hub-estudio` e `hub-rotinas`. Um fluxo pesado deixa de consumir o limite da conversa de todos. O Hub hoje lê uma variável só: precisa passar a ler uma por uso, com a atual como padrão.
### Caminho 2 em detalhe: assento por pessoa
Já funciona. A pessoa cria um token em Ajustes e cadastra o endereço `/mcp` no aplicativo dela. Passa a ter carteira, check-ins, atas e notas, com a permissão dela, e o consumo sai da assinatura dela.
O que falta para virar rotina da equipe:
- Publicar `hub_metodos` e `hub_midia_cliente`, para a pessoa ter os mesmos métodos fora do Hub. {lo}
- Testar uma pessoa por provedor durante uma semana, anotando quanto trabalho cabe no assento.
- Gravar de volta: o resultado feito fora precisa virar entrega ou nota no Hub. Hoje só `hub_acervo_salvar` e as atas gravam.
### Caminho 3 em detalhe: executor por pessoa
Proposta. Não existe. É um programa pequeno que roda na máquina da pessoa, ou em um contêiner só dela, onde ela mesma fez login no agente de terminal.
@passos
* A pessoa registra o executor :: Com um token do Hub. O executor informa o que tem: Claude Code, Codex, OpenCode ou outro.
* O Hub cria o trabalho :: Um fluxo ou uma conversa com `execucao` escolhido. Vai para a fila daquela pessoa.
* O executor busca :: Ele chama o Hub, nunca o contrário. Assim não precisa abrir porta na rede da pessoa.
* O agente roda :: Dentro de uma pasta só daquele cliente, com o `/mcp` do Hub ligado. Métodos e permissões são os mesmos.
* O executor devolve eventos :: Traduzidos para os mesmos nomes de [Contrato do fluxo](#stream). A tela não sabe a diferença.
* Se o executor estiver desligado :: O trabalho espera um prazo curto e cai no caminho 1, se a pessoa permitir.

```
POST /api/executor/registrar              { "nome": "...", "agentes": ["claude", "codex"] }   -> { "id" }
GET  /api/executor/:id/trabalho           espera até 25 s por trabalho novo                   -> 200 ou 204
POST /api/executor/:id/trabalho/:t/eventos   [ { "t": "passo", ... }, { "t": "texto", "d": "..." } ]
POST /api/executor/:id/trabalho/:t/fim       { "estado": "pronto | falhou", "uso": { "tokens": 0 } }
```
O Hub nunca recebe, guarda nem vê a credencial da assinatura.
### Caminho 4 em detalhe: conta ligada no gateway
O LiteLLM documenta dois casos. **Copilot:** cada pessoa liga a própria conta pelo painel do gateway, e o acesso fica cifrado no banco dele. **ChatGPT:** o login é feito fora do gateway, antes de ele subir, e vale **um login por gateway**. Todas as pessoas sairiam pela mesma conta, e ter duas contas exige dois gateways. O gasto aparece como zero, então só o limite por minuto funciona ([documentação](https://docs.litellm.ai/docs/providers/chatgpt)). Por isso não serve de base para uma equipe.
### Tabelas propostas
Proposta para o schema `ops`. **Nada disto existe no banco.** Segue as convenções das migrações.
```
-- PROPOSTA
create table ops.ia_fonte (
  id            uuid primary key default gen_random_uuid(),
  rotulo        text not null,                       -- "API principal", "Codex da equipe"
  provedor      text not null,                       -- openai, anthropic, google, openrouter, opencode...
  tipo          text not null check (tipo in ('chave_api','credito_plano','assento','executor')),
  pessoa_id     uuid references core.pessoa(id),     -- vazio = da empresa
  credencial    text,                                -- NOME da credencial no gateway ou no cofre. Nunca a chave
  teto_mes_usd  numeric(10,2),
  estado        text not null default 'ativa' check (estado in ('ativa','limite','pausada','erro')),
  volta_em      timestamptz,                         -- quando a janela do provedor reabre
  criado_em     timestamptz not null default now(),
  atualizado_em timestamptz not null default now(),
  check (tipo not in ('assento','executor') or pessoa_id is not null)   -- assento sempre tem dono
);

create table ops.ia_fila (                           -- a ordem por área
  area      text not null check (area in ('conversa','fluxos','estudio','imagens','bibliotecario','rotinas','auxiliares')),
  apelido   text not null,                           -- hub-rapido, hub-padrao, hub-forte, hub-visao
  fonte_id  uuid not null references ops.ia_fonte(id) on delete cascade,
  ordem     smallint not null,
  primary key (area, apelido, fonte_id)
);

create table ops.ia_uso (                            -- uma linha por chamada
  id             bigint generated always as identity primary key,
  criado_em      timestamptz not null default now(),
  pessoa_id      uuid references core.pessoa(id),
  fonte_id       uuid references ops.ia_fonte(id),
  area           text not null,
  agente         text,
  metodo         text,
  cliente_id     bigint references core.cliente(id),
  modelo         text not null,
  tokens_entrada int, tokens_cache int, tokens_saida int,
  custo_usd      numeric(12,6),
  ms             int,
  resultado      text not null default 'ok'          -- ok, limite, erro, trocou
);
create index on ops.ia_uso (criado_em desc);
create index on ops.ia_uso (pessoa_id, criado_em desc);
```
Se o volume crescer, `ia_uso` entra na lista de tabelas divididas por mês. **Nunca grave ali o texto da conversa.**
### Começar pequeno
Oito passos. Cada um pode parar no meio e já deixa o sistema melhor.
@passos
* Arrumar os nomes que não respondem :: Corrigir ou retirar `gpt-6.1-terra` e `muse-spark-13-contrib`. Nenhuma linha de código do Hub se você criar os nomes no gateway.
* Fixar a versão do LiteLLM :: E copiar o Postgres dele. É lá que estão os modelos e as chaves.
* Separar as chaves :: Quatro chaves, com teto mensal e limite por minuto.
* Mandar quem é a pessoa :: `user` e `metadata` nos quatro pontos do código. A partir daqui existe medição.
* Trocar nome por apelido :: `hub-rapido`, `hub-padrao`, `hub-forte`, `hub-visao`, pelas variáveis que já existem. Ajustar a lista fechada dos fluxos.
* Pôr a segunda fonte no mesmo apelido :: E fazer o teste do cabo: desligue a primeira no meio de uma conversa. Ninguém deve perceber.
* Uma pessoa por provedor no `/mcp` :: Uma semana, com anotação de quanto coube no assento.
* Tabelas e tela :: `ops.ia_fonte`, `ia_fila`, `ia_uso` e as rotas de [B9](#b9).

### Pronto quando
- Cada pessoa tem um teto, e passar dele dá uma mensagem clara, não um erro.
- O consumo aparece por pessoa, área, agente e fonte.
- Desligar a fonte principal leva à reserva sem ninguém perceber.
- Um fluxo pesado não atrasa a conversa.
- Entra um provedor novo sem publicar o Hub.
- Nenhum log tem chave nem texto de conversa.
**Se não decidir:** o Hub segue com uma chave, sem medição por pessoa e com duas fontes que são do mesmo modelo. Se elas falharem juntas, a IA inteira para.
