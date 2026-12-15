# Arquitetura de dados e contexto do Hub (PIA)

**Versão do documento:** 1.0 · **Data:** dezembro de 2026 · **Produto:** Hub 1.1.0 (linha Current)
**Método:** modelo C4 (contexto → contêineres → componentes), catálogo de dados, fluxos de sequência e registro de decisões (ADR). Diagrama visual: `arquitetura-hub-2026-12.svg`.

> Arquitetura de dados e contexto do Hub de agentes da Peretto & Co. Versão para leitura externa: descreve o desenho e os princípios, sem detalhes de infraestrutura interna.

---

## 1. Em uma página

O Hub é **um sistema que dá contexto certo ao agente certo, para a pessoa certa, e deixa o humano decidir o que sai.** Três ideias organizam tudo:

1. **Identidade e carteira primeiro.** Antes de qualquer dado ser lido, o Hub resolve *quem é a pessoa* e *quais clientes são dela*. Todo agente, rotina ou ferramenta herda esse recorte.
2. **Duas fontes de verdade, um modelo de contexto.** O estado operacional vive em dois bancos Supabase (PROD/Memória e DADOS) mais o Ekyte. O Hub monta, por cliente, um *dossiê* (fatos com fonte e data) e é só esse dossiê que o modelo lê.
3. **A IA propõe, o humano aprova, a aprovação ensina.** Saídas entram como rascunho. O que é aprovado ou ajustado volta como memória do cliente.

---

## 2. Nível 1 — Contexto do sistema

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

---

## 3. Nível 2 — Contêineres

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

---

## 4. Nível 3 — Componentes do Hub (dentro do Hub)

| Camada | O que faz |
|---|---|
| **Identidade e acesso** | Resolve o usuário; a carteira é formada pelos clientes atribuídos e pelos serviços em que a pessoa atua; nega por padrão. Admin também só vê a própria carteira ("Ver como" para exceção) |
| **Contexto** | Monta o dossiê do cliente (check-in × combinado × execução), guarda o acervo (notas e imagens) e a memória por cliente |
| **Agentes e fluxos** | Agentes com objetivo, ferramentas só de leitura, nível de autonomia, revisão humana e histórico (Sentinela, Ata, Check-in, Estúdio, Tráfego, Sofia) |
| **Modelos** | Chamada ao gateway (cadeia sem modelos gratuitos), busca na web e conectores MCP que a própria pessoa liga (isolados entre usuários) |
| **Produção** | Criativos, páginas e auditorias; texto e logo sempre pelo nosso renderizador |
| **Colaboração** | Livro de FCAs (registro imutável e compartilhado) e repositórios de trabalho |
| **Superfície externa** | Servidor MCP e API REST para agentes de terminal, com a mesma regra de acesso nas duas portas |

### 4.1 Camada de integrações (MCP e conectores)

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

## 5. Catálogo de dados

### 5.1 Fontes de verdade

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

### 5.2 Estado do Hub fora dos bancos

| Conteúdo | Observação |
|---|---|
| Livro de FCAs | um registro imutável por FCA; acesso por lista explícita |
| Estado dos workflows de agente | retomáveis |
| Tokens pessoais de agentes | só o hash fica guardado; limite de 10 ativos por pessoa |
| Caixa de entrada, foco, adiadas, resumo diário, acervo | notas e imagens por cliente |

### 5.3 O que **não** é armazenado
Senhas em texto, chaves de modelo (ficam no ambiente do contêiner ou no LiteLLM), tokens de API em claro, e dados pessoais de clientes finais além do que os check-ins e atas já contêm.

---

## 6. Como o contexto chega ao agente (o "framework")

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

### Níveis de autonomia

| Nível | Exemplos hoje | Regra |
|---|---|---|
| **Sozinho** | Ler, resumir, alertar (Sentinela, dossiê) | só leitura, com fonte |
| **Rascunho** | Ata, copy, arte, plano de sprint | nada vai ao ar sem aprovação |
| **Sempre humano** | Criar ou alterar tarefa no Ekyte, gastar verba, falar com o cliente | fora do alcance dos agentes |

---

## 7. Fluxos de sequência

### 7.1 Municiar a ata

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
  H-->>P: dossiê; a pessoa seleciona item a item
  P->>H: insere na ata (rascunho)
```

### 7.2 Estúdio em conversa (agente com ferramentas)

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
  R-->>P: arte atualizada; Desfazer disponível
```

---

## 8. Decisões de arquitetura (ADR resumidos)

| # | Decisão | Motivo | Consequência |
|---|---|---|---|
| ADR-1 | Um processo Node sem framework, front estático | Velocidade de entrega com um desenvolvedor | Código concentrado; exige mapa e testes |
| ADR-2 | Dois bancos: PROD (execução e memória) e DADOS (operação) | Separar o que o Hub gera do que a operação V4 já tem | Glossário obrigatório (seção 9) |
| ADR-3 | Carteira por serviço, não por card comercial | O card histórico não recebe mudanças feitas depois | Medição: muitas pessoas tinham clientes ativos que o desenho antigo não mostrava |
| ADR-4 | Nega por padrão; falha de escopo = lista vazia | Preferir esconder a vazar | Pode parecer "sem dados"; logs mostram o motivo |
| ADR-5 | Agente só escreve rascunho; sem criar tarefa no Ekyte | Confiança: IA que entrega resultado direto sem revisão falha | Mais um clique, risco menor |
| ADR-6 | Gateway único de modelos, sem *free* | Custo, previsibilidade e qualidade | Cadeia precisa de chaves válidas; teste antes de confiar no modelo |
| ADR-7 | Texto e logo sempre pelo nosso renderizador | Modelo de imagem erra texto | Imagem só para fundo |
| ADR-8 | Memória por cliente a partir das decisões | Cada aprovação deve ensinar | Taxa de aceite só aparece com 5+ decisões |
| ADR-9 | Mesma função serve REST e MCP | Uma regra de acesso, duas portas | Ferramenta nova nasce com as duas portas |

---

## 9. Glossário

| Termo | Significado |
|---|---|
| **PROD** = **Memória** | Projeto Supabase `memória`; execuções, aprovações, memória vetorial |
| **DADOS** | Projeto Supabase Ops (Ops); clientes, check-ins, atas, auditoria |
| **Carteira** | Clientes atribuídos a uma pessoa; recorte de tudo que ela vê |
| **Dossiê** | Fatos de um cliente com fonte e data, montados antes de chamar o modelo |
| **JEV** | Modelo roteador preferido; hoje DeepSeek responde até o registro no gateway |
| **Rascunho** | Qualquer saída de agente; só vira definitiva com decisão humana |
| **Fila única** | Lista do coordenador: aprovações, atas, planning, entregas e marcações |
