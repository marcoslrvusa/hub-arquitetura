# Arquitetura de dados e contexto do Hub (PIA)

**Versão:** 1.1 · **Data:** dezembro de 2026 · **Produto:** Hub 1.1.0 · **Método:** C4 (contexto, contêineres, componentes), catálogo e classificação de dados, fronteiras de confiança e ameaças, atributos de qualidade, registro de decisões (ADR) e roteiro com critérios de saída. Diagrama: `arquitetura-hub-2026-12.svg`.

> **Convenção.** Onde o texto diz *"a definir"*, a decisão ou a medição ainda não existe. Metas são **propostas**, não compromissos. Nada neste documento é promessa sobre o que está em desenvolvimento.

---

## 0. Para a liderança: o que é e o que proteger

O Hub é a camada que junta os dados da operação, entrega o contexto certo à IA e deixa a decisão com a pessoa. Esta seção responde, em linguagem simples, o que uma liderança precisa saber para **proteger o ativo e não depender de uma única pessoa**.

### 0.1 Seis perguntas que a liderança deve saber responder

| Pergunta | Resposta hoje |
|---|---|
| Onde estão os dados dos clientes? | Em dois bancos (um de execução e memória, outro da operação) e no Ekyte. O Hub lê; a operação V4 continua sendo a origem do dado. |
| Quem vê o quê? | Cada pessoa vê só a carteira dela, inclusive o admin. A IA herda exatamente o mesmo limite. |
| O que a IA faz sozinha? | Ler e resumir. Tudo que sai é rascunho. Criar tarefa, gastar verba e falar com o cliente são sempre decisão humana. |
| Para onde o dado vai fora da empresa? | O texto do dossiê do cliente vai ao provedor de modelo. A política de retenção desses provedores é uma decisão em aberto (D1). |
| Como cada pessoa conecta suas ferramentas? | Conexão individual, com secret próprio gerado na ferramenta. A tecnologia pode pré-configurar acessos compartilhados e seguros. |
| Dá para auditar? | Ações sensíveis ficam registradas. O prazo de guarda e a exclusão ainda precisam ser definidos (D2). |

### 0.2 Continuidade: o que garantir para não depender de uma pessoa

| O que garantir | Por que importa | Situação |
|---|---|---|
| Código versionado, com histórico de cada mudança | Permite voltar atrás e saber quem mudou o quê | **Ok** (repositório `hub-de-agentes-v4peretto`) |
| Deploy com backup do código, checagem de sintaxe e de saúde, e retorno ao backup | Uma publicação ruim não derruba o Hub | **Ok** |
| Documentação da arquitetura e do fluxo de dados | Reduz o risco de conhecimento concentrado | **Ok** (este documento) |
| Servidor de aplicações gerenciado por painel (Dokploy) | Operação padronizada, sem ajuste manual solto | **Ok** |
| Segunda pessoa treinada para operar e dar suporte | Se uma pessoa sai, o Hub continua | **Em andamento** |
| Repositório sob a organização, com mais de um administrador | O repositório é o ativo; hoje o remoto está na conta do mantenedor | **Ação:** criar cópia/transferir para a organização |
| Backup dos bancos com restauração testada | Backup sem teste de restauração não é backup | **Ação:** agendar e testar (RPO e RTO) |
| Acessos de administração (servidor, bancos, DNS, gateway) com pelo menos duas pessoas | Se uma pessoa perde acesso, o Hub não pode parar | **Validar com a Tecnologia** |
| Secrets em cofre, com rotação | Credencial de terceiros é risco de segurança | **Ação:** definir rotação (D3) |
| Domínios e DNS na conta da empresa | Quem controla o endereço controla o acesso | **Validar com a Tecnologia** |

> Leitura rápida: **Ok** é o que já existe e dá para demonstrar. **Ação** é trabalho com dono e prazo a definir. **Validar** é o que provavelmente já está certo, mas ninguém confirmou por escrito.

---|---|---|
| Acessos de administração (servidor, bancos, DNS, repositório, gateway de modelos) em nome da empresa e com pelo menos duas pessoas | Se uma pessoa sai ou perde acesso, o Hub não pode parar | A confirmar |
| Repositório `hub-de-agentes-v4peretto` (Hub, 38 agentes, skills e documentação): dono da conta que o hospeda e cópia sob a organização | O repositório é o ativo; hoje o remoto está na conta do mantenedor, não na organização | A definir |
| Cópia de segurança dos bancos e do estado do Hub, com restauração testada | Backup sem teste de restauração não é backup | A definir |
| Documentação atualizada e uma segunda pessoa treinada | Reduz o risco de conhecimento concentrado | Em andamento (este documento) |
| Secrets em cofre, com rotação | Credencial de terceiros é risco de segurança | A definir (D3) |
| Domínios e DNS na conta da empresa | Quem controla o endereço controla o acesso | A confirmar |

> Leitura rápida: o que está **a confirmar** ou **a definir** é trabalho para a tecnologia e a liderança decidirem juntas. Nada aqui é falha confirmada; é a lista do que precisa ter dono.

---

## 1. Sumário executivo

**Tese.** O Hub entrega o contexto certo ao agente certo, para a pessoa certa, e mantém o humano como decisor do que sai. A arquitetura se organiza em torno de uma ideia: **o contexto é produto, não prompt**. Cada resposta de agente nasce de fatos com fonte e data, recortados pela carteira de quem pergunta.

**Como funciona, em três linhas.**
1. *Identidade e carteira primeiro:* ninguém lê dado de cliente que não é seu, nem por agente.
2. *Duas fontes de verdade operacionais* (PROD e DADOS) mais o Ekyte; o Hub só monta, por cliente, um **dossiê** e é isso que o modelo lê.
3. *A IA propõe; o humano aprova; a aprovação ensina:* toda saída é rascunho e cada decisão vira memória do cliente.

**Estado.** Em produção: dossiê, atas, check-in, Estúdio em conversa, Livro de FCAs, API e MCP para agentes de terminal, carteira por serviço. Em desenvolvimento: tela única com chat e alertas, regras aprendidas, cofre de conexões individuais, subida direta de campanhas.

**O que precisa de decisão** (seção 12): provedores de modelo e dados de cliente, retenção e exclusão, proteção dos secrets de conexão, credencial individual versus compartilhada em ações que gastam verba, e a fonte única para consolidação (IPO e aquisições).

---

## 2. Contexto, objetivos e atributos de qualidade

**Problema.** A operação gera dado em muitos lugares (Ekyte, check-ins, mídia, CRM, atas). Quem coordena precisa **tocar muitas carteiras e saber o que acontece** sem abrir dez telas; o time precisa de IA que ajude sem inventar.

**Objetivos.**
- Um ponto de entrada (chat e alertas) que responde e guia.
- Dado operacional centralizado e rastreável, preparado para consolidação (IPO e aquisições).
- IA com autonomia proporcional ao risco.

**Não objetivos.** Substituir o Ekyte; criar ou alterar tarefas sozinho; gastar verba sem aprovação; ser um produto genérico de IA.

**Atributos de qualidade, em ordem de prioridade.**

| # | Atributo | Por que vem aqui |
|---|---|---|
| 1 | **Segurança e isolamento por cliente** | Vazamento entre carteiras é o pior erro possível |
| 2 | **Confiabilidade da informação** | Um número inventado desfaz a confiança no Hub |
| 3 | **Rastreabilidade** | Auditoria e due diligence pedem "quem fez o quê, com que dado" |
| 4 | **Custo previsível** | Modelo pago, limite por usuário e por imagem |
| 5 | **Simplicidade de uso** | A pessoa só interage; sem "um milhão de botões" |
| 6 | **Evolutividade** | Conectores e agentes novos sem reescrever o núcleo |

---

## 3. Visão arquitetural

### 3.1 Nível 1 — Contexto do sistema

Quem usa o Hub e com quais sistemas externos ele conversa.

```mermaid
flowchart LR
  subgraph Pessoas
    GT[Gestor / Account / CS]
    CO[Coordenador]
    AD[Admin do Hub]
    DEV[Agente de terminal<br/>Claude Code, OpenCode, Cursor]
  end
  HUB((Hub PIA))
  GT --> HUB
  CO --> HUB
  AD --> HUB
  DEV -- "MCP /mcp e REST /api/v1<br/>token pessoal" --> HUB
  HUB -- "tarefas, workspaces" --> EKYTE[(Ekyte)]
  HUB -- "modelos de linguagem" --> LLM[Gateway de modelos<br/>LiteLLM + JEV]
  HUB -- "estado operacional" --> SB[(Supabase<br/>PROD e DADOS)]
  HUB -- "automação" --> N8N[n8n]
  HUB -- "campanhas (leitura)" --> ADS[Meta Ads / Google Ads]
  HUB -- "avisos" --> CHAT[Google Chat / e-mail]
  HUB -- "imagem, pesquisa web" --> EXT[OpenRouter, busca web]
  HUB -- "páginas publicadas" --> PAG[Peretto Pages<br/>domínio de páginas]
```

| Ator ou sistema | Relação | Selo |
|---|---|---|
| Pessoas do time (gestor, account, CS, coordenador, admin) | Navegador, cookie de sessão | |
| Agentes de terminal | Servidor MCP e API REST com token pessoal, só leitura e **rascunho** de ata | |
| Ekyte | Origem das tarefas e do "executado"; o Hub **lê**. Criação de tarefa só com aprovação humana | |
| LiteLLM + JEV | Único caminho de modelo (cadeia sem modelos *free*) | JEV é o roteador preferido; até o registro, um modelo pago responde |
| Supabase PROD e DADOS | Estado operacional (seção 5) | |
| n8n | Automações antigas (aprovação e criação de tarefas); **não** é dependência dos agentes novos |  |
| Meta e Google Ads | Leitura de performance para o Tráfego | leitura; escrita em desenvolvimento |
| Google Chat e e-mail | Resumo diário e avisos (opt-in) | chat |

### 3.2 Nível 2 — Contêineres

O núcleo continua sendo um ambiente OpenCode por pessoa, que clona o repositório de agentes e skills; sobre ele há uma camada de produto (o Hub) entre a pessoa e os agentes.

```mermaid
flowchart TB
  U[Pessoa no navegador] --> CF[Cloudflare<br/>DNS + proxy]
  CF --> GW[Gateway de entrada<br/>autenticação por sessão]
  GW --> AUTH[Serviço de login<br/>cadastro e senha]
  GW --> PIA[Hub PIA<br/>API + telas]
  GW --> OC[OpenCode Web<br/>1 ambiente por pessoa]
  PIA --> LLM[Gateway de modelos]
  OC --> LLM
  PIA --> PROD[(Banco PROD<br/>execução e memória)]
  PIA --> DADOS[(Banco DADOS<br/>operação)]
  PIA --> VOL[(Estado do Hub<br/>FCAs, workflows, acervo)]
  PIA --> EK[Ekyte API]
  PIA --> N8N[n8n]
  PIA --> AIS[Auditoria<br/>AI Search]
  PIA --> PG[Peretto Pages]
  OC -- "clone na entrada" --> GH[Repositório de<br/>agentes e skills]
```

| Contêiner | Responsabilidade |
|---|---|
| **Entrada (DNS e proxy)** | Entrada pública única por serviço |
| **Gateway** | Autentica a sessão e entrega a identidade ao Hub; rotas de integração validam token próprio |
| **Serviço de login** | Login, cadastro com aprovação e redefinição de senha |
| **Hub (PIA)** | Todas as telas, as rotas de API, os agentes e os fluxos |
| **Ambiente OpenCode (por pessoa)** | Sessões de agente para quem trabalha no terminal ou no navegador; clona o repositório de agentes e skills na entrada |
| **Gateway de modelos** | Chave por usuário, cadeia de modelos, limites e custo |
| **Automação (n8n e cronjobs)** | Rotinas legadas e consultas agendadas |
| **Auditoria de AI Search** | Gera relatório em PDF para o agente de SEO |
| **Páginas publicadas** | Publica páginas criadas no Hub |

### 3.3 Nível 3 — Componentes do Hub

| Camada | O que faz |
|---|---|
| **Identidade e acesso** | Resolve o usuário; a carteira é formada pelos clientes atribuídos e pelos serviços em que a pessoa atua; nega por padrão. Admin também só vê a própria carteira ("Ver como" para exceção) |
| **Contexto** | Monta o dossiê do cliente (check-in × combinado × execução), guarda o acervo (notas e imagens) e a memória por cliente |
| **Agentes e fluxos** | Agentes com objetivo, ferramentas só de leitura, nível de autonomia, revisão humana e histórico (Sentinela, Ata, Check-in, Estúdio, Tráfego, Sofia) |
| **Modelos** | Chamada ao gateway (cadeia sem modelos gratuitos), busca na web e conectores MCP que a própria pessoa liga (isolados entre usuários) |
| **Produção** | Criativos, páginas e auditorias; texto e logo sempre pelo nosso renderizador |
| **Colaboração** | Livro de FCAs (registro imutável e compartilhado) e repositórios de trabalho |
| **Superfície externa** | Servidor MCP e API REST para agentes de terminal, com a mesma regra de acesso nas duas portas |

### 3.4 Camada de integrações (MCP e conectores)

O Hub conversa com sistemas externos por **conectores**. A regra de ouro: **a conexão é individual**. Cada pessoa usa as próprias credenciais, então o Hub nunca enxerga mais do que a pessoa enxergaria direto na ferramenta.

```mermaid
flowchart LR
  P[Pessoa] --> HUB[Hub]
  HUB --> COFRE[(Cofre de conexões<br/>1 por usuário, isolado)]
  COFRE --> MCP[Cliente MCP<br/>HTTP, sem stdio, anti-SSRF]
  MCP --> DRIVE[Google Drive]
  MCP --> EK[Ekyte]
  MCP --> ADS[Meta Ads · Google Ads · TikTok · LinkedIn]
  MCP --> AN[GA4 · Search Console]
  MCP --> CRM[HubSpot · Kommo]
  MCP --> EC[Shopify · Tray]
  MCP --> COL[Calendar · Meet · Chat]
  MCP --> OUT[Outros MCPs de rede]
```

**Como a pessoa conecta hoje.** Cada pessoa gera um **secret (token de API) no painel de API da própria ferramenta** e cadastra no Hub; o time de tecnologia pode deixar pré-configurado quando for um acesso compartilhado e seguro. A conexão fica ligada ao usuário: ferramentas de MCP de outra pessoa são bloqueadas no turno do agente.

| Conector | Papel | Situação hoje |
|---|---|---|
| **Ekyte** | Tarefas e "executado"; token por workspace | em uso (leitura; criar tarefa só com aprovação) |
| **Google Drive** | Ler e guardar arquivos; envio de saídas por MCP | previsto como conexão individual (MCP de Drive da pessoa) |
| **Meta Ads, Google Ads** | Performance de campanhas | leitura via dados do Tráfego; **escrita em desenvolvimento** |
| **GA4, Search Console** | Analytics e busca orgânica | previstos, mesma regra individual |
| **TikTok Ads, LinkedIn Ads** | Mídia paga | previstos |
| **HubSpot, Kommo** | CRM e comercial | previstos |
| **Shopify, Tray** | E-commerce | previstos |
| **Google Calendar, Meet, Chat** | Agenda, reuniões, avisos | Chat em uso (resumo diário); demais previstos |
| **Outros MCPs de rede** | Qualquer servidor MCP via HTTP | suportado; a própria pessoa adiciona |

**Em desenvolvimento: módulo de integração e subida direta de campanhas.** Hoje o Hub **lê** mídia e **propõe**; a subida direta (criar e ajustar campanha nas plataformas) é o próximo módulo e entrará no nível "sempre humano": o agente prepara, a pessoa aprova, só então a ação sai com a credencial dela.

**Limites de segurança já valem:** só servidores de rede (sem executar comando local), bloqueio de endereços internos (anti-SSRF), tamanho máximo de resposta e tempo limite por chamada.

---

## 4. Dados e contexto

### 4.1 Fontes de verdade

| Dado | Onde fica | Quem escreve | Quem lê | Sensibilidade |
|---|---|---|---|---|
| Clientes (catálogo canônico) | DADOS | sistema operacional V4 (origem) | todo o Hub, via carteira | média |
| Serviços e pessoas por cliente | DADOS | sistema operacional V4 (origem) | escopo de carteira | média |
| Check-ins (ROPRE) | DADOS | Hub (workflow de check-in) | dossiê da ata, Sentinela | alta |
| Atas e auditoria | DADOS | Hub e agentes (só rascunho) | quem tem o cliente | alta |
| Tráfego (clientes, metas, orçamentos) | banco do Tráfego | GT Commander | painel de Tráfego | alta |
| Execuções, aprovações, templates | PROD | Hub, n8n | fila única, painel de agentes | média |
| Memória vetorial dos agentes | PROD | Hub | agentes | alta |
| Tarefas e "executado" | Ekyte (externo) | Ekyte | Hub (somente leitura) | média |

### 4.2 Estado do Hub fora dos bancos

| Conteúdo | Observação |
|---|---|
| Livro de FCAs | um registro imutável por FCA; acesso por lista explícita |
| Estado dos workflows de agente | retomáveis |
| Tokens pessoais de agentes | só o hash fica guardado; limite de 10 ativos por pessoa |
| Caixa de entrada, foco, adiadas, resumo diário, acervo | notas e imagens por cliente |

### 4.3 O que não é armazenado
Senhas em texto, chaves de modelo (ficam no ambiente do contêiner ou no LiteLLM), tokens de API em claro, e dados pessoais de clientes finais além do que os check-ins e atas já contêm.

### 4.4 Classificação dos dados

| Classe | Exemplos | Regra |
|---|---|---|
| **Restrito** | Check-ins, atas, números de performance, tokens e secrets | Só quem tem o cliente; nunca em log em claro |
| **Interno** | Rotinas, aprovações, memória por cliente, auditoria | Time e admin conforme o papel |
| **Público** | Páginas publicadas, relatórios entregues ao cliente | Após aprovação humana |

### 4.5 Como o contexto chega ao agente (o framework)

Esta é a resposta curta para "como funciona o contexto". Seis passos, sempre nesta ordem:

```mermaid
flowchart LR
  A[1 Identidade<br/>quem é] --> B[2 Carteira<br/>quais clientes]
  B --> C[3 Coleta<br/>fatos com fonte e data]
  C --> D[4 Montagem<br/>dossiê com limites]
  D --> E[5 Modelo<br/>cadeia sem free]
  E --> F[6 Saída validada<br/>rascunho + aprovação]
  F -->|decisão e motivo| M[(Memória do cliente)]
  M --> C
```

1. **Identidade.** O gateway entrega a identidade da sessão; sem ela a API responde 401. Tokens pessoais valem só para o servidor MCP e a API de agentes.
2. **Carteira.** Só clientes atribuídos à pessoa. Se o escopo falhar, a lista vem **vazia**, nunca "todos".
3. **Coleta.** Cada fato vem com fonte e data: check-in, combinados, tarefas do Ekyte, tráfego, acervo. Regra de honestidade: "combinado sem tarefa" é "sem evidência", nunca "não foi feito". Erro de fonte aparece como erro, não como "sem dados" .
4. **Montagem.** Dossiê por cliente, cache de 10 min, no máximo 8 clientes por consulta, tetos de tamanho por campo. Só esse texto entra no prompt.
5. **Modelo.** Cadeia fixa no gateway (`gpt-6.1-terra` → `deepseek-v4-flash-0731` → …), com 20 requisições por minuto por usuário. **Nenhum modelo gratuito** em lugar nenhum do Hub. Resposta de modelo gratuito é recusada.
6. **Saída validada.** A IA propõe; o Hub valida o formato (patches de peça passam por uma lista fixa de campos), grava como **rascunho**, e a pessoa aprova, ajusta ou descarta. Motivo de reprovação vira memória "evitar" daquele cliente e volta ao passo 3.

### 4.6 Níveis de autonomia

| Nível | Exemplos hoje | Regra |
|---|---|---|
| **Sozinho** | Ler, resumir, alertar (Sentinela, dossiê) | só leitura, com fonte |
| **Rascunho** | Ata, copy, arte, plano de sprint | nada vai ao ar sem aprovação |
| **Sempre humano** | Criar ou alterar tarefa no Ekyte, gastar verba, falar com o cliente | fora do alcance dos agentes |

---

## 5. Fluxos de sequência

### 5.1 Municiar a ata

```mermaid
sequenceDiagram
  participant P as Pessoa
  participant H as Hub
  participant D as DADOS
  participant E as Ekyte
  participant M as Modelo
  P->>H: pede dossiê (clientes, período)
  H->>H: identidade + carteira (nega o que não é dela)
  H->>D: check-ins, combinados, auditoria
  H->>E: tarefas executadas
  H->>M: fatos com fonte e data (cruzamento)
  M-->>H: "combinado × executado × atenção"
  H-->>P: dossiê, a pessoa seleciona item a item
  P->>H: insere na ata (rascunho)
```

### 5.2 Estúdio em conversa (agente com ferramentas)

```mermaid
sequenceDiagram
  participant P as Pessoa
  participant C as Chat
  participant A as Agente
  participant R as Renderizador
  P->>C: "anúncio para a clínica"
  C->>A: mensagem + peça atual + cliente
  A->>A: kit_marca, contexto_cliente, pesquisar, gerar_imagem
  A-->>C: passos visíveis e patch
  C->>R: patch validado (lista de campos permitidos)
  R-->>P: arte atualizada, Desfazer disponível
```

---

## 6. Fronteiras de confiança e modelo de ameaças

**Fronteiras.** (a) navegador ↔ Hub; (b) Hub ↔ bancos e Ekyte; (c) Hub ↔ gateway de modelos e provedores externos; (d) Hub ↔ conectores MCP de cada pessoa; (e) agente de terminal ↔ Hub (token pessoal).

| Ameaça | Cenário | Controle existente | Risco residual |
|---|---|---|---|
| **Vazamento entre clientes** | Pessoa ou agente lê carteira alheia | Carteira por serviço; nega por padrão; falha de escopo = lista vazia; admin também só vê a própria carteira ("Ver como" para exceção) | Baixo; depende da qualidade da base de atribuição |
| **Injeção de prompt por dado** | Texto de check-in ou de site tenta comandar o agente | Agentes com ferramentas só de leitura; saída em rascunho; patches de peça só em campos permitidos; revisão humana | Médio: o rascunho pode conter texto indevido; por isso a aprovação é obrigatória |
| **Token de agente roubado** | Token pessoal vazado | Só o hash é guardado; validade máxima; limite de ativos por pessoa e de chamadas por minuto; permissões iguais às do dono | Baixo a médio; revogação imediata pela pessoa |
| **SSRF por conector** | MCP aponta para endereço interno | Só servidores de rede; bloqueio de IP interno, redirecionamentos e DNS fixado; limite de tamanho e tempo | Baixo |
| **Ação indevida do agente** | Agente cria tarefa ou gasta verba | Agentes não escrevem no Ekyte; subida de campanhas fica no nível "sempre humano" | Baixo |
| **Dado de cliente sai para provedor de modelo** | O dossiê textual é enviado ao modelo da cadeia | Gateway único; cadeia paga; limite por usuário | **A decidir** (D1): contratos e política de retenção dos provedores |
| **Credencial de conector exposta** | Secret de MCP de uma pessoa vaza | Conexão individual e isolada entre usuários | **A decidir** (D3): proteção do secret em repouso e rotação |

---

## 7. Atributos de qualidade: estado, lacuna e meta proposta

| Atributo | Estado hoje | Lacuna | Meta proposta |
|---|---|---|---|
| **Segurança** | Identidade por sessão; carteira nega por padrão; tokens com hash; sem modelo gratuito | Proteção e rotação de secrets de conexão a definir | Revisão trimestral de acessos; rotação definida |
| **Confiabilidade da informação** | Fato com fonte e data; "sem evidência" ≠ "não foi feito"; erro de fonte aparece como erro | Verificação ponta a ponta em produção com dado real | Toda afirmação numérica tem fonte exibível |
| **Disponibilidade** | Deploy com backup, checagem de sintaxe e de saúde, retorno ao backup | Metas de recuperação e restore testado a definir | RPO e RTO acordados e testados |
| **Observabilidade** | Auditoria de ações; painel de custo por usuário; taxa de aceite dos agentes | Métricas de latência e erro, alertas | Painel único de saúde e custo |
| **Custo** | Cadeia paga; 20 requisições por minuto por usuário; teto de imagens | Orçamento mensal por unidade | Alerta a 80% do orçamento |
| **Privacidade** | Acesso por carteira | Retenção, exclusão e base legal a definir (seção 8) | Política publicada e aplicada |
| **Desempenho** | Cache do dossiê (10 min) e do escopo (3 min) | Travadas percebidas, ainda sem medição | Interação de menu abaixo de 200 ms (medida) |
| **Evolutividade** | Mesma regra de acesso para API e MCP; módulos isolados | Núcleo concentrado em um arquivo grande, testes parciais | Núcleo dividido por domínio, testes nos fluxos críticos |

---

## 8. Dados de uso, retenção e saída de dados

**O que o Hub registra sobre o uso** (e onde):

| Dado de uso | Destino | Quem vê | Retenção |
|---|---|---|---|
| Ações sensíveis (criar, alterar, aprovar) | Registro de auditoria (banco DADOS) | Admin | **A definir** |
| Execuções e aprovações de rotinas | Banco PROD | Dono da rotina, coordenador, admin | **A definir** |
| Decisões sobre saídas de agente (aceitar, ajustar, motivo) | Memória do cliente (PROD) | Quem tem o cliente | Enquanto o cliente for ativo (proposta) |
| Custo e volume por modelo e usuário | Gateway de modelos | Admin | Definido no gateway; **a confirmar** |
| Prompts e respostas completos | **A confirmar** se são gravados e onde | — | — |
| Navegação (cliques, telas) | **A confirmar** se existe telemetria | — | — |

**Saída de dados.** O Hub envia ao provedor de modelo o **dossiê textual** do cliente consultado. Não envia senhas nem tokens. Enviar ou não nome do cliente, e usar ou não dados sensíveis, é decisão a tomar (D1).

**Princípios propostos.** Minimização (só o necessário ao pedido), finalidade (uso operacional), exclusão a pedido por cliente e por pessoa, e registro do que saiu para fora.

---

## 9. Decisões de arquitetura (ADR)

| # | Decisão | Alternativas consideradas | Motivo | Consequência e custo |
|---|---|---|---|---|
| 1 | Um núcleo de aplicação, sem framework, front estático | Microsserviços; framework completo | Um desenvolvedor, velocidade de entrega | Concentração de código; exige mapa e testes. Revisitar quando houver mais pessoas no núcleo |
| 2 | Dois bancos: PROD (execução e memória) e DADOS (operação) | Banco único | Separar o que o Hub gera do que a operação V4 já tem | Glossário obrigatório; duas conexões |
| 3 | Carteira por serviço, não pelo card comercial | Manter o card histórico | O card não recebe mudanças posteriores | Depende da qualidade da base de serviços |
| 4 | Nega por padrão; falha de escopo = lista vazia | Falhar aberto | Esconder é mais barato que vazar | Pode parecer "sem dados"; o log explica |
| 5 | Agente escreve só rascunho; nunca cria tarefa | Autonomia total | IA que entrega resultado sem revisão falha | Um clique a mais por decisão |
| 6 | Gateway único de modelos, sem modelo gratuito | Chamada direta por módulo; modelos gratuitos | Custo, previsibilidade, qualidade e troca de provedor num ponto | Depende de chaves válidas no gateway |
| 7 | Texto e logo sempre no nosso renderizador | Texto gerado pelo modelo de imagem | Modelo de imagem erra texto | Imagem só para fundo |
| 8 | Memória por cliente alimentada pelas decisões | Prompt fixo por agente | Cada aprovação ensina | Taxa de aceite só com 5 ou mais decisões |
| 9 | Mesma função serve API REST e MCP | Duas implementações | Uma regra de acesso, duas portas | Ferramenta nova nasce com as duas |
| 10 | **Conexão individual a conectores** (secret por usuário) | Conta de serviço compartilhada | Menor privilégio e trilha de auditoria por pessoa | Onboarding por pessoa; tecnologia pode pré-configurar acessos compartilhados e seguros |

---

## 10. Operação e responsabilidades

| Área | Responsável (proposta) | Observação |
|---|---|---|
| Produto e direção | Liderança do Hub | Define fluxo e prioridades |
| Plataforma, deploy, banco, gateway | Tecnologia | Hoje concentrada em uma pessoa |
| Dado de clientes e serviços (origem) | Operação V4 | O Hub lê; não é dono do dado de origem |
| Acessos e credenciais de conectores | Cada pessoa (individual) ou Tecnologia (compartilhado) | Quem rotaciona: **a definir** |
| Aprovação de saídas de agente | Dono da carteira | Coordenador para exceções |
| Decisões de privacidade e retenção | **A definir** | D2 |

**Mudança segura.** Todo deploy: conferência do que está no ar, backup, envio, checagem de sintaxe e de saúde, e retorno ao backup se falhar.

---

## 11. Roteiro, com critérios de saída

| Horizonte | Entrega | Critério de saída |
|---|---|---|
| **Hoje (em produção)** | Dossiê, atas, check-in, Estúdio em conversa, Livro de FCAs, API e MCP, carteira por serviço | Uso real por mais de uma pessoa |
| **Até janeiro de 2027 (proposta)** | Tela única com chat e alertas; regras aprendidas; cofre de conexões individuais; política de dados de uso validada | O coordenador acompanha a carteira e decide sem abrir outra tela; toda ação de agente tem registro de auditoria |
| **Depois** | Subida direta de campanhas (aprovação humana, credencial individual); conectores previstos | Ação preparada pelo agente, aprovada por pessoa e executada com a credencial dela, com registro |

---

## 12. Decisões em aberto

| # | Decisão | Por que importa | Dono |
|---|---|---|---|
| D1 | Provedores de modelo: o que pode ser enviado, contratos, retenção | Dado de cliente sai da empresa | A definir |
| D2 | Retenção e exclusão (auditoria, memória, prompts) | Privacidade e due diligence | A definir |
| D3 | Proteção e rotação dos secrets de conexão | Credencial de terceiros | Tecnologia |
| D4 | Credencial individual ou compartilhada para ações que gastam verba | Responsabilidade e trilha | A definir |
| D5 | Fonte única de verdade para consolidação (IPO e aquisições) | Evita dado duplicado e divergente | A definir |

---

## 13. Glossário

| Termo | Significado |
|---|---|
| **PROD** | Banco de execução e memória do Hub (rotinas, aprovações, memória vetorial) |
| **DADOS** | Banco da operação (clientes, check-ins, atas, auditoria) |
| **Carteira** | Clientes atribuídos a uma pessoa; recorte de tudo que ela vê |
| **Dossiê** | Fatos de um cliente, com fonte e data, montados antes de chamar o modelo |
| **Rascunho** | Qualquer saída de agente; só vira definitiva com decisão humana |
| **Fila única** | Lista do coordenador: aprovações, atas, planning, entregas e marcações |
| **JEV** | Roteador de modelos preferido |
