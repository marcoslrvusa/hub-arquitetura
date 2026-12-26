@sec bancos | Bancos e roteador | Dados | Bancos: qual vale, e para quê | Dois projetos Supabase. Um roteador no código decide, tabela por tabela, qual atende cada chamada.
@tab Banco | Papel hoje | Quem grava
**MEMORIA** | O banco do Hub. Tem os 8 schemas novos e, ao lado, o `public` antigo que já era dele | Hub, n8n (execuções) e quem edita direto
**DADOS** | Fonte de consulta. Clientes, serviços, check-ins, mídia, WhatsApp, NPS, CSAT e metas. Contém o schema `gtcommander` | n8n e Pipefy. O Hub só em três tabelas
A chave é `HUB_BANCO_UNICO=1`, ligada em produção desde 25/12/2026 e conferida em 26/12.
### Como o roteador decide
Arquivo `modules/banco_unico.js`, função `destino()`. A ordem é esta:
@passos
* A chave está desligada? :: Então ele não interfere e o Hub usa os dois bancos como antes.
* É login ou arquivo? :: Caminho fora de `/rest/v1` vai para o MEMORIA.
* É o catálogo completo? :: A lista de todas as tabelas, usada na consulta em linguagem natural, vem do DADOS.
* A tabela tem ponte e não foi forçada para o antigo? :: Leitura de tabela alimentada por fora vai ao DADOS. O resto vai ao MEMORIA, pelos schemas `legacy_dados`, `legacy_prod` e `legacy_gt`.
* Sem ponte, ou forçada? :: Vai ao banco antigo daquele grupo. Para o grupo "prod", o antigo é o `public` do próprio MEMORIA.
* É gravação que cairia no DADOS? :: Bloqueada com 403 e uma linha no log: `[banco-unico] gravação bloqueada`. Só passa se a tabela estiver em `HUB_DADOS_ESCRITA`.

### Onde cada tabela é lida e gravada em produção
Resultado do próprio roteador, executado com as variáveis reais do servidor:
@tab Lê de | Grava em | Tabelas
MEMORIA, schemas novos | MEMORIA, schemas novos | `app_settings`, `hub_atas`, `hub_auditoria`, `hub_checklist`, `intranet_conversas`, `intranet_mensagens`, `intranet_leituras`, `intranet_google_tokens`, `notas`, `pia_conversations`, `pia_messages`, `chat_conversations`, `chat_messages`, `pia_fca`, `pia_mcp_servers`, `pia_memoria`, `pia_plano_midia`
MEMORIA, schemas novos | MEMORIA, schemas novos | Do painel de tráfego: `gt_metas`, `gt_anotacoes`, `limites_mensais`, `orcamentos_mensais`, `feedbacks_ia`
MEMORIA, `public` antigo | MEMORIA, `public` antigo | `routine_runs`, `pending_approvals`, `approvals`, `agent_memories`, `agent_outputs`, `agent_queue`, `agent_queue_log`, `agent_routing_stats`, `agent_sessions`, `artifacts`, `bi_acomp_mes`, `bi_ticket_medio`, `clientes_mrr`, `matriz_operacional`, `mission_controls`, `okr_pace_monthly_agg`, `okr_pace_snapshots`, `pia_secrets`, `rotina_agenda`, `routine_schedules`. Só leitura: `routine_templates`, `v_okr_pace_latest`
DADOS | DADOS, por exceção | `50TranscricaoCheckin`, `fato_roi_lancamento_mensal`, `whatsapp_sinaleira_diaria`. Outro sistema também grava nelas
DADOS | Bloqueado | 37 tabelas, entre elas `fca`, `clientes_notas`, `clientes_okr_metas`, `bsc_metricas`, `ekyte_tasks`, `squad_insights`, `pessoa_squads`, `16Crise`, `15Monetizacao`
DADOS | MEMORIA, se um dia o Hub gravar | 33 tabelas que o Hub só consulta: `11Service`, `12CentralClientes`, `DBClientes`, `DBProdutos`, `DBSquads`, `app_perfis`, `atribuicao_clientes`, `service_product_pessoas`, `f_gerenciador_meta`, `f_gerenciador_google_ad`, `v_google_campanha_semanal`, `nps_saber`, `csat_saber`, `whatsapp_combinados`, `whatsapp_reclamacoes`, `resumo_semanal`, `resumo_mensal` e outras. Do tráfego: `clientes`, `contas_anuncio`, `historico_performance`
DADOS | não se aplica | Sem ponte: `DBPessoas`, `v_google_keyword_semanal`, `v_google_search_term_semanal`, visões `vw_*` e a função de consulta da IA
@cuidado **Isto surpreende quem olha o banco.** As execuções e aprovações do Hub ainda são gravadas no `public` antigo, e não em `ops.execucao` e `ops.aprovacao`. A carga copiou o histórico para `ops`, mas o dia a dia não chega lá. Foi uma escolha para o n8n continuar gravando no mesmo lugar. Quem for construir em cima de `ops` precisa virar essa chave antes.
Nas últimas 48 horas não houve nenhuma gravação bloqueada no log do servidor.
### Se for virar `ops`
Antes de tirar `routine_runs` de `HUB_LEGADO_FORCADO`, resolva um ponto: o Hub manda o id antigo da pessoa e `ops.execucao.pessoa_id` tem chave estrangeira para `core.pessoa(id)`. O id antigo ficou em `core.pessoa.legado_prod_id`. A visão de compatibilidade não traduz um no outro, então a gravação falharia. Traduza na visão ou no código, teste com uma execução e só depois vire.
### O que são as pontes
São visões no MEMORIA com os nomes e as colunas antigas, apontando para as tabelas novas. Existem para o código não precisar mudar de uma vez.
- `legacy_dados`, `legacy_prod`, `legacy_gt`: 97 visões e 29 tabelas espelho.
- São **geradas** a partir de `db/mapa.js`. Não edite à mão: mude o mapa e rode `db/scripts/gerar-ponte.js`.
- Código novo deve usar os schemas novos direto.

@sec modelo | Modelo de dados | - | O modelo: 8 schemas | 89 tabelas, 73 chaves estrangeiras, 257 índices, 184 políticas de acesso, 280 partições. Treze migrações em `db/migrations`.
@tab Schema | Para que serve | Tabelas principais
`core` (16) | Pessoas, clientes, serviços e quem atende quem | `pessoa`, `squad`, `pessoa_squad`, `cliente`, `cliente_alias`, `servico`, `produto`, `contrato`, `atribuicao`, `central_cliente`, `configuracao`, `segredo`
`ops` (14) | Rotinas, execuções, aprovações e filas | `rotina`, `agendamento`, `execucao`, `aprovacao`, `permissao_agente`, `fila`, `fila_evento`, `sessao_agente`, `artefato`
`mem` (7) | Memória e conhecimento | `memoria_agente` (vetor de 1536), `memoria_usuario`, `fca`, `plano_midia`, `insight_squad`, `servidor_mcp`, `feedback_ia`
`chat` (8) | Conversas do chat antigo e intranet | `conversa`, `mensagem`, `nota`, `intranet_conversa`, `intranet_mensagem`
`intel` (18) | Tudo que se sabe do cliente | `checkin`, `ata`, `checklist`, `reuniao`, `combinado`, `reclamacao`, `nps`, `csat`, `okr_meta`, `okr_pace`, `resumo_periodico`, `sinaleira_dia`
`traffic` (17) | Mídia paga | `conta`, `campanha`, `anuncio`, `fato_meta_semana`, `fato_google_dia`, `alerta`, e as do painel: `gt_conta`, `gt_historico`, `gt_orcamento`, `gt_limite`, `gt_meta`, `gt_anotacao`
`bi` (6) | Números consolidados | `cliente_mrr`, `acompanhamento_mes`, `ticket_medio`, `matriz_operacional`, `carteira_investidor_mensal`, `roi_lancamento_mensal`
`audit` (3) | Trilha | `evento` (só aceita inserção), `alerta_automacao`, `limite_taxa`
### Chaves que você vai usar
- **Cliente:** `core.cliente.id` é o número do cartão no Pipefy. Cliente criado pelo Hub começa em 100.000.000.000 para nunca bater com os de lá.
- **Pessoa:** `core.pessoa.id` é uuid. `pipefy_id`, `legado_prod_id` e `legado_dados_id` ligam aos sistemas antigos.
- **Nome de cliente:** varia entre sistemas. `core.cliente_alias` guarda as variações normalizadas. O código ainda decide acesso **por nome**, não por id.
- **Quem atende:** `core.atribuicao` liga serviço, cliente e pessoa com período de vigência, sem sobreposição.
### Partições
Sete tabelas são divididas por mês: `ops.execucao`, `ops.evento_sessao`, `chat.mensagem`, `audit.evento`, `traffic.fato_meta_semana`, `traffic.fato_google_dia` e `traffic.gt_historico`. Vão de 01/2024 a 03/2027, mais uma partição padrão. A função `app.manter_particoes()` cria as próximas.
### Agendamentos dentro do banco
A migração 0006 cria cinco tarefas de `pg_cron`. Se a extensão não estiver disponível, ela só avisa e **segue sem criar**. {co}
@tab Tarefa | Quando | O que faz
`hub_particoes` | dia 1, 03:05 | Cria as partições dos próximos meses
`hub_retencao` | domingo, 03:30 | Apaga partição vencida das tabelas com prazo ativo
`hub_mv_okr` | minuto 10 de cada hora | Atualiza `bi.mv_okr_pace_mensal`
`hub_limpa_taxa` | a cada 10 minutos | Limpa `audit.limite_taxa`
`hub_libera_fila` | a cada minuto | Devolve à fila o que foi reservado e venceu
```
-- confira se existem e se estão rodando bem
select jobname, schedule, active from cron.job order by 1;
select j.jobname, d.status, d.return_message, d.start_time
from cron.job_run_details d join cron.job j using (jobid)
order by d.start_time desc limit 20;
```
@cuidado `hub_retencao` **apaga de verdade**. Só `ops.evento_sessao` está com prazo ativo, de 6 meses. Os outros prazos existem na tabela `app.retencao`, desligados. Ver [D11](#d11).
### Convenções
- `criado_em` existe em 68 das 89 tabelas, `atualizado_em` em 42 e `versao` (trava de concorrência) em 7: cliente, contrato, pessoa, squad, aprovação, fila e rotina.
- Toda tabela tem comentário no banco; nas colunas, a cobertura é parcial. O dicionário completo, gerado das migrações, está no repositório em `db/DICIONARIO.md`.
- Gatilho de auditoria em pessoa, cliente, contrato, atribuição, configuração, aprovação e rotina. Como o Hub usa a chave de serviço, o gatilho registra o serviço, não a pessoa. Quem fez o quê está em `hub_auditoria`.

@sec metricas | Métricas | - | Métricas: o que vem pronto e o que é calculado na hora | O ponto de maior ganho para o Hub, e é seu.
### Já chega calculado
@tab Onde | O que traz | Quem atualiza
`v_google_campanha_semanal` | Custo, cliques, conversões e parcela de impressão por semana | visão no DADOS
`v_okr_pace_latest` | Semáforo de metas em quatro níveis | por fora do Hub {co}
`bi.mv_okr_pace_mensal` | Consolidado mensal de metas | `pg_cron`, de hora em hora
`fato_carteira_investidor_mensal` | Carteira por mês, com saída de cliente | por fora do Hub {co}
`resumo_semanal`, `resumo_mensal` | Resumo de conversas de WhatsApp | por fora do Hub {co}
`gtcommander.historico_performance` | Investido e resultado por dia e conta | por fora do Hub {co}
### Calculado no código a cada pedido
@tab Número | Onde | Memória curta
Painel do squad: NPS, CSAT, ROI, saída, metas, semáforo | `obterPainelSquad`, no servidor | 60 segundos
ROI mensal, com retirada de duplicata por cliente | rota `/api/roi-mensal` | 5 minutos
Painel de tráfego: série, totais, campanhas, período anterior | rotas `/api/gt/*` | não encontrada
Fila de aprovação: contagens | rotas de aprovação | 5 minutos
Mídia do cliente para a IA | `modules/midia.js` {ar} | 10 minutos
Risco do cliente | revisão da carteira, no servidor | {co}
Estatísticas de uso | rota `/api/estatisticas`. Os tokens são **estimados** por tamanho de texto | sim
### Quatro armadilhas dos dados de mídia
- A tabela da Meta é **diária**, embora a coluna se chame `data_semana`. A do Google é **semanal**. Nunca some as duas em um custo só.
- A coluna `resultados` da Meta muda de sentido conforme o objetivo da campanha: pode ser alcance, clique, conversa ou compra. Quem decide o sentido é `resultado_indicador`. A regra única está em `modules/midia.js`.
- A API REST do Supabase costuma cortar em 1.000 linhas por resposta. O histórico é lido em páginas, mas a árvore de campanhas pede 5.000 de uma vez. {co} o limite do projeto em Settings, API.
- Muitas leituras transformam erro em lista vazia. **Tela vazia não prova que não há dado.** Olhe o log do contêiner.
### O que vale pré-calcular primeiro
Proposta, em ordem de ganho:
@tab Visão proposta | Uma linha por | Substitui
`bi.cliente_semana` | cliente e semana | Painel do squad, risco, leitura de carteira da IA
`traffic.conta_dia` | conta, plataforma e dia, com conversão pela regra única | Totais, série e ritmo de verba
`traffic.campanha_dia` | campanha e dia | Árvore de campanhas sem corte de linhas
`bi.squad_mes` | squad e mês | Painel mensal, ROI e saída de clientes
Cada uma precisa de uma coluna `calculado_em`, para a tela dizer de quando é o número. Quem calcula e onde é a [decisão D3](#d3).

@sec acesso | Do login à permissão | - | Do login à permissão | Os passos entre a pessoa digitar a senha e o Hub decidir se ela vê um cliente.
@passos
* Login :: Um serviço separado confere a senha e cria a sessão. Guarda o cadastro dele em arquivo próprio.
* Gateway :: Confere a sessão e diz ao Hub quem é a pessoa. O Hub só confia no que vem do gateway.
* Identidade :: Rota `/api` sem usuário responde 401. Quem cuida é `identidade.js`.
* "Ver como" :: A administração pode ver o Hub como outra pessoa. É só leitura: toda gravação responde 403, e fica na auditoria.
* Perfil :: Lê `DB_Pessoas_Atualizado` no MEMORIA e, se não achar, `DBPessoas` no DADOS.
* Papel e squads :: Lê `app_perfis`, com ajustes em `app_settings`, chave `hub.escopo_papeis`. Papéis: `adm`, `head`, `coordenador`, `usuario`.
* Carteira :: Soma as atribuições de `atribuicao_clientes`, os serviços em `service_product_pessoas` e `11Service` e, para coordenação, os clientes do squad. Fica na memória por 3 minutos.
* Decisão :: `podeAcessarCliente()` responde sim ou não, comparando pelo **nome** do cliente e suas variações.

### Os pontos que você precisa saber
- **Carteira aberta ou fechada.** O Hub tem os dois modos, por variável. Qual usar é a [decisão D13](#d13), e a situação atual está no anexo.
- **Hoje quem confere a permissão é o código do Hub.** As políticas do banco existem em todas as tabelas novas e ainda não participam. Ver [D6](#d6).
- **As duas regras não são iguais.** A do banco usa `core.atribuicao` vigente e squads. A do código soma `atribuicao_clientes` e exclui algumas fases. Alinhe antes de ligar a do banco.
- **O papel no front é só visual.** Esconder um botão não protege nada. Toda rota confere de novo.
- **Token de agente** herda exatamente a permissão de quem o criou.
@nota Os pontos de acesso a corrigir, com arquivo, linha, como testar e como resolver, estão no anexo de segurança entregue por fora.

@sec disco | O que está em disco | - | O que está em disco, e não no banco | Quem troca de servidor sem copiar os volumes perde tudo desta lista.
@tab Pasta no contêiner | O que tem | Módulo
`/app/data/assistente` | Conversas do chat, por pessoa | `assistente.js`
`/app/data/workflows` | Fluxos e versões dos documentos | `workflows.js`
`/app/data/agentes` | Tokens (só a impressão digital), decisões, memória por cliente | `agentes.js`, `agentes-memoria.js`
`/app/data/estudio` | Desenhos, imagens, marca dos clientes, fichas | `estudio*.js`
`/app/data/pages` | Páginas publicadas, contatos recebidos, estatísticas | `pages.js`
`/app/data/account_planning` | Planejamentos e envios | servidor
`/app/data/trafego` | Pedidos registrados pelo copiloto de tráfego | `trafego-chat.js`
`/app/data/fca` | Registros de FCA | `fca-registro.js`
`/app/data/repos` | Conexões de repositório, cifradas | `repos.js`
`/app/inbox` | Caixa de decisões, foco, adiados, dispensas, preferências do resumo diário, notas por cliente (`acervo`) | servidor, `acervo.js`
`/app/entregas` | Arquivos entregues, com a ficha de cada um | servidor
Fora das pastas acima | Contadores de uso gravados na raiz do contêiner. **Somem quando ele é recriado** | servidor
São três volumes do Docker: `data`, `inbox` e `entregas`. Hoje o maior é o de páginas, com 43 MB de um total de 49 MB em `data`. Pequeno e barato de copiar todo dia.
@cuidado Existe um script de cópia no repositório (`infra/monitor/backup-volume.sh`), que guarda 14 cópias. Ele cobre `data` e `inbox`, **mas não `entregas`**, e aponta para o nome do contêiner antigo. Confira se está instalado e corrija os dois pontos. {co}

@sec carga | Carga e pendências | - | Carga do banco e o que ficou pendente | O histórico já foi copiado. O que resta é virar quem grava.
### Estado da carga
- Estrutura aplicada e dados carregados em 21/12/2026. Conferência: 99 de 103 relações batem linha a linha, e as 4 diferenças têm explicação no `db/README.md`.
- Doze relações pesadas **não** foram copiadas de propósito, por causa do limite de 500 MB: `f_gerenciador_meta` (295 mil linhas), `f_gerenciador_google_ad` (105 mil), `ekyte_time_trackings` (104 mil), `ekyte_tasks` (60 mil), `d_ad_meta`, `d_ad_google`, `d_ad_group_google`, `d_audience_google`, `d_public_meta`, `meta_spend_diario_log`, `ekyte_activities_performance` e `historico_performance`. Continuam no DADOS.
@cuidado Não rode a carga completa de novo. Desde 23/12/2026 há edição direta no MEMORIA e ela seria perdida.
### Pendências, em ordem
@tab Pendência | Como resolver | Pronto quando
`core.pos_carga()` estoura o tempo pela API | Rodar `select core.pos_carga();` no SQL Editor, com tempo maior | Termina sem erro
Escritores do n8n e do Pipefy ainda gravam no DADOS | Repontar um por um, começando pelas três tabelas de exceção | A tabela sai de `HUB_DADOS_ESCRITA` e o Hub vê o dado novo no MEMORIA
Execuções e aprovações no `public` antigo | Traduzir o id da pessoa, repontar o n8n, tirar de `HUB_LEGADO_FORCADO` | Execução nova aparece em `ops.execucao`
Leituras de identidade no DADOS | Passar a ler `core.pessoa` e `core.atribuicao` | Login e carteira funcionam com o DADOS desligado em teste
Consulta em linguagem natural só enxerga o DADOS | Criar função equivalente no MEMORIA, com papel só de leitura | A IA consulta ata e memória
`rotinas_email_fallback` não existe | Criar a tabela ou retirar a gravação. Hoje falha calada e responde certo | Registro aparece, ou o código sai
Colunas que não existem em `pending_approvals` | O Hub manda `run_id`, `modelo` e `gerado_em`. Criar ou parar de mandar | Gravação sem aviso
Tabelas de armazém: 238 tabelas e 64 visões sem modelo | Decidir quais o Hub precisa. O resto fica com quem alimenta | Lista fechada, com dono
Plano gratuito | 500 MB e sem cópia automática. Ver [D7](#d7) | Plano ou cópia própria no ar
### Comandos
```
cd db
npm ci && npm test                                   # Postgres simulado: não toca em banco real
node etl/migrar.js --verificar                       # compara contagens
node etl/migrar.js --so=nome_da_relacao --dry-run    # mostra o que faria, sem gravar
```
