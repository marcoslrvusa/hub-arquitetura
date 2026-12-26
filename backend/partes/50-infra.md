@sec processo | O processo do Hub | Infraestrutura | O processo do Hub | Um contêiner, um processo Node, uma porta.
@tab Item | Valor
Linguagem | Node 20.20, sem framework, sem `package.json`
Porta | 8080 dentro do contêiner
Memória | 2 GB de limite no contêiner, 1,5 GB para o Node. Em repouso usa perto de 70 MB
Processador | sem limite definido
Reinício | sozinho, a menos que alguém pare
Saúde | `GET /api/health`. Diz se o processo está de pé. **Não testa banco, n8n nem IA**
Imagem | Cada arquivo `.js` da raiz é copiado pelo nome no `Dockerfile`. Arquivo novo sem linha lá não existe em produção
Montado de fora, só leitura | `modules/`, `www/app`, `www/fotos`, pastas de skills e agentes, matriz de clientes
Montado de fora, com gravação | `/app/data`, `/app/inbox`, `/app/entregas`
### Ordem de atendimento de um pedido
Páginas públicas, identidade, "ver como", conferência de origem interna, módulos (`assistente`, `estudio`, `agentes`, `workflows`, atas, Ekyte, acervo, tráfego, páginas), rotas antigas e, por fim, arquivos. **A ordem importa**: rota nova em módulo precisa entrar antes das antigas.
### Rotas por prefixo
São 306 rotas no inventário de 11/12/2026 (`docs/api-inventory.json`). As linhas citadas nele já andaram; os caminhos continuam certos.
@tab Prefixo | Assunto | Lê e grava em
`/api/assistente` | Conversa | disco
`/api/wf` | Fluxos | disco
`/api/estudio` | Artes e marca | disco, Oficina
`/api/v1`, `/mcp`, `/api/hub-tokens` | Agentes de fora | o mesmo do Hub
`/api/runs`, `/api/rotinas`, `/api/aprovacoes`, `/api/queue`, `/api/csm-review` | Rotinas e aprovações | MEMORIA e n8n
`/api/clientes`, `/api/cliente`, `/api/checkins`, `/api/meu-dia`, `/api/squads` | Carteira | DADOS
`/api/rituais` | Atas | MEMORIA
`/api/account-planning`, `/api/plano-acao` | Planejamento | disco e DADOS
`/api/gt`, `/api/trafego` | Mídia paga | `gtcommander`, DADOS, disco
`/api/okr`, `/api/okr-pace`, `/api/roi-*` | Metas e retorno | DADOS e MEMORIA
`/api/ekyte*` | Tarefas | MCP do Ekyte
`/api/entregas`, `/api/arquivos` | Arquivos | disco
`/api/inbox`, `/api/digest`, `/api/dispensar`, `/api/marcar` | Avisos e preferências | disco
`/api/acervo`, `/api/memoria/cliente` | Notas e memória | disco
`/api/ia/*` | Módulo de contexto por cliente | DADOS e planilha
@nota O prefixo `/api/ia/` já tem dono. Por isso as rotas do item [B9](#b9) usam `/api/conexoes-ia`.
### Variáveis de ambiente
São mais de 110. Aqui estão as que mudam comportamento, por grupo. Não há conferência na partida: **variável ausente muda o comportamento em silêncio.**
@tab Grupo | Variáveis | Observação
Banco | `SUPABASE_URL`, `SUPABASE_SERVICE_KEY`, `SUPABASE_DADOS_URL`, `SUPABASE_DADOS_KEY` | As duas primeiras são o MEMORIA
Roteador | `HUB_BANCO_UNICO`, `HUB_DADOS_ESCRITA`, `HUB_LEGADO_FORCADO` | As três definidas em produção. Ver [Bancos](#bancos)
Acesso | Variáveis de identidade e de escopo | Nomes, valores e situação atual no anexo
Segredos | `HUB_TOKEN_SECRET`, `MCP_VAULT_KEY`, `HUB_REPOS_KEY` | Trocar `MCP_VAULT_KEY` desconecta os conectores de todos
IA | `LITELLM_VIRTUAL_KEY`, `LITELLM_GATEWAY_URL`, `ASSISTENTE_MODELOS_*`, `WORKFLOW_MODELS`, `VISION_MODEL`, `JEV_*` | Só a chave está definida. A produção tem `LITELLM_BASE_URL`, que a conversa não lê: vale o endereço padrão do código
Busca na web | `EXA_API_KEY`, `TAVILY_API_KEY`, `BRAVE_API_KEY`, `SERPER_API_KEY` | Nenhuma definida. A busca usa a Exa sem chave, com limite. Se falhar, tenta DuckDuckGo e depois Bing
Imagem por IA | `ESTUDIO_IMAGE_KEY`, `OPENROUTER_API_KEY` | Não definidas. Por isso não há geração de imagem
Peças | `OFICINA_URL`, `OFICINA_CHAVE` | Definidas. Vêm do arquivo de composição da Oficina
Rotinas | `RUNNER_POS_CHECKIN`, `SWEEP_SEM_CHECKIN_ON`, `ESCALADA_ON`, `DIGEST_ON`, `APROV_EXPIRAR` ligadas por padrão. `AG_AGENDA`, `RUNS_EXPIRAR` desligadas por padrão | Ver [Rotinas](#rotinas)
Integrações | `N8N_BASE_URL`, `N8N_API_KEY`, `N8N_DISJUNTOR`, `EKYTE_MCP_TOKEN` e um token do Ekyte por pessoa, `AISEARCH_*` | O token por pessoa é o que permite gravar no Ekyte em nome dela
Google | `GOOGLE_CLIENT_ID`, `GOOGLE_CLIENT_SECRET` | Não definidas. O Google Chat dentro do Hub fica desligado
Front | `HUB_FRONT=app` | Põe o front novo na raiz. Sem ela, volta a versão antiga
@cuidado Senha e chave em variável: use só letras, números, ponto e hífen. Caracteres como `#`, `$`, `%` e `*` podem ser cortados ou trocados no caminho entre o painel, o arquivo de ambiente e o contêiner.

@sec rotinas | Rotinas automáticas | - | O que roda sozinho | Dentro do Hub, dentro do banco e no servidor. Duas do servidor falham hoje.
### Dentro do Hub
@tab Rotina | De quanto em quanto | O que faz | Chave
Pós check-in | 5 minutos | Check-in dos últimos 3 dias dispara a rotina no n8n, até 5 por vez | `RUNNER_POS_CHECKIN`
Cliente sem check-in | 1 vez por dia útil, depois das 7h | Cliente há 7 dias sem check-in vira proposta | `SWEEP_SEM_CHECKIN_ON`
Manutenção da fila | 5 e 30 minutos | Execução presa há mais de 30 minutos vira falha. Aprovação vencida expira em 7 dias, ou 48 horas nas diárias | `APROV_EXPIRAR`
Escalada | 30 minutos | Lembrete em 24 horas, aviso à coordenação em 48 horas | `ESCALADA_ON`
Resumo diário | 1 minuto | Envia a quem ativou | `DIGEST_ON`
Sentinela da carteira | 10 minutos, age na segunda a partir de 07:30 | Resumo semanal por coordenação | `AG_AGENDA`, desligada
Limpezas | 30 a 60 segundos | Memória curta, conexões paradas, estatísticas das páginas | sem chave
### No servidor, fora do Hub
@tab Tarefa do sistema | Quando | Estado
Orquestrador antigo de agentes | a cada 15 minutos | **Falha sempre.** Não encontra `SUPABASE_URL`. É da versão anterior: provavelmente pode ser removido
Conciliação de clientes (`conciliacao_clientes.py`) | todo dia, 06:17 | **Falha sempre** desde a troca de versão. Procura o contêiner antigo, que está parado. Aponte para o novo
Limpeza de imagens do Docker | periódica | funciona. Cuidado: pode apagar a imagem `hubia:anterior`, que é a sua volta {co}
A conciliação gera dois arquivos que o Hub lê para casar nomes de cliente entre sistemas: `hub_clientes_map.json` e `hub_conciliacao.json`. Enquanto ela falha, o Hub usa a última versão gerada.
### Dentro do banco
Cinco tarefas de `pg_cron`, na tabela de [Modelo de dados](#modelo).

@sec publicar | Publicar, voltar e testar | - | Publicar, voltar e testar | O caminho real de hoje, e onde ele é frágil.
### O que precisa de quê
@tab Mudou | Como entra | Reinicia?
Tela (`www/app`) | Copiar a pasta. Vale no próximo carregamento | não
Método (`modules/skills`) | Copiar o arquivo. Vale em 15 segundos | não
Módulo (`modules/*.js`) | Copiar e reiniciar o contêiner | sim
Servidor (`.js` da raiz) | Montar imagem nova | sim
Variável de ambiente | Recriar o contêiner | sim
### Publicação completa
Script `deploy-hubia.sh`. Na ordem: copia o código, guarda a imagem atual como `hubia:anterior`, monta a nova, confere a sintaxe dos arquivos da raiz, troca só o serviço do Hub, espera até 40 segundos pela saúde e testa três endereços. Com o argumento `app`, copia só o front.
### Voltar
```
docker tag hubia:anterior hubia:<etiqueta em uso>
docker compose ... up -d --no-build --no-deps hubia
```
Para voltar à versão anterior do Hub inteira há um comando de troca no servidor (`nova`, `antiga`, `estado`). Ele troca o gateway e liga só uma das duas. O que foi gravado na nova não aparece na antiga.
### Onde é frágil
- Só existe **um** nível de volta.
- Voltar a imagem não volta `modules/` nem `www/app`, porque ficam fora dela. Guarde uma cópia das duas pastas antes.
- A conferência de sintaxe não cobre `modules/`.
- Se só `modules/` mudou, a imagem pode sair igual e o Docker não recriar o contêiner. O código velho continua em memória. Reinicie sempre.
- O script imprime a saúde ruim, mas **não volta sozinho**.
- Nenhum passo roda os testes. Rode antes.
- Um outro script mais antigo, `deploy-tudo.sh`, publica no contêiner antigo. Não use.
### Testes
@tab Conjunto | Comando | Observação
Painel | `node --test test/ testes/` | Na sua máquina, sem rede. Em 26/12/2026: 211 de 211
Banco | `cd db && npm ci && npm test` | Postgres simulado. Aplica as 13 migrações, confere visões, carga e roteador
Login | `node --test infra/auth/testes/` | 14 casos
Conjunto antigo | `testes/rodar-tests.sh` | **Não use.** Roda dentro da produção, chama modelo pago e aponta para o contêiner antigo
### Lista de conferência depois de publicar
- O contêiner está `healthy` e o log não tem `Cannot find module`.
- A tela abre e lista a carteira.
- Uma pergunta simples responde ao vivo, sem chegar tudo de uma vez.
- Um fluxo pequeno chega à revisão.
- O log não tem `gravação bloqueada`.
- `/mcp` responde 401 sem token.
