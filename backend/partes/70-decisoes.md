@sec decisoes | Como usar as decisões | Suas decisões | As decisões que são suas | Quatorze escolhas de dados e infraestrutura. Cada uma traz o contexto, os caminhos, o custo e uma recomendação.
A recomendação é um ponto de partida, não uma ordem. Se escolher outro caminho, registre o motivo em uma linha: evita refazer a conversa.
Se for decidir só três agora, decida estas: [onde a conversa mora](#d1), porque trava B2. [Como o pote começa](#pote), porque separa chaves e consumo. [Cópia de segurança](#d7), porque o plano atual não inclui.

@sec d1 | D1. Onde a conversa mora | - | D1. Onde a conversa mora | {de} Trava o item B2.
**Contexto.** Cada conversa é um arquivo em disco, na pasta de quem escreveu. Não dá para listar por cliente nem buscar por conteúdo. O schema `chat` existe, mas só recebe o chat antigo e a intranet.
@tab Caminho | Ganha | Custa
A. Banco: `chat.conversa` e `chat.mensagem` | Listar por cliente, busca, cópia junto com o banco, mais de uma cópia do Hub | Trocar a gravação em um só lugar do código. Tirar imagens e resultados longos para o Storage, para caber no plano
B. Disco com índice por cliente | Rápido de fazer | Continua preso a um servidor e sem busca
C. Os dois: banco para a lista, disco para o conteúdo | Meio caminho rápido | Dois lugares para manter iguais
**Recomendação: A.** Grave a mensagem em `chat.mensagem` com o conteúdo em JSON e o anexo no Storage. Mantenha a leitura do disco para as antigas, sem migrar tudo de uma vez.
**Se não decidir:** B2 não anda, e uma falha no volume leva todas as conversas.
```
-- o mínimo que a tela precisa, a conferir com as colunas que já existem em chat.conversa
conversa: id, pessoa_id, cliente_id, titulo, compartilhada, criada_em, atualizada_em
mensagem: id, conversa_id, papel, agente, metodo, conteudo jsonb, modelo, tokens jsonb, criado_em
```

@sec d2 | D2. Um processo ou vários | - | D2. Um processo ou vários, e a fila | {de} Decide até onde o Hub cresce.
**Contexto.** Resposta em andamento, aprovação pendente, limites e fila de fluxos vivem na memória de um processo. As rotinas internas também. Ele tem folga: em repouso usa perto de 70 MB.
@tab Caminho | Ganha | Custa
A. Continuar com um, maior | Nada muda | Publicar derruba respostas em andamento. Um fluxo pesado divide processador com a tela
B. Um para a tela, outro para trabalho longo | A tela não sente os fluxos. Publica um sem derrubar o outro | Uma fila no banco. `ops.fila` já tem reserva com `SKIP LOCKED` na função `ops.reservar_demanda`
C. Várias cópias iguais | Aguenta muito mais gente | Tirar todo estado da memória, Redis ou banco para limites, e trava nas rotinas
**Recomendação: B**, quando os fluxos ou a Oficina começarem a disputar processador. Até lá, A.
**Se não decidir:** funciona, com publicação sentida por quem estiver usando.
@nota Não precisa de Redis nem de sistema de fila novo para B. O Postgres já resolve no volume atual.

@sec d3 | D3. Quem calcula as métricas | - | D3. Quem calcula as métricas | {de} O maior ganho de velocidade e de confiança nos números.
**Contexto.** O Hub refaz contas a cada pedido, a partir de tabelas brutas. Duas telas podem calcular a mesma coisa de jeitos diferentes. A IA lê dado cru e gasta tokens à toa.
@tab Caminho | Ganha | Custa
A. Visão materializada com `pg_cron` | Tudo em SQL, perto do dado | Só enxerga o que está no mesmo banco. A mídia pesada está no DADOS
B. Quem carrega já grava o consolidado | O número nasce pronto e datado | A regra fica no coletor. Precisa estar no Git
C. Continuar no código, com memória maior | Nada a construir | Continua lento e com risco de dois números
**Recomendação: B para mídia e A para o resto.** Uma tabela por assunto, com `calculado_em` e a regra em um lugar só. Comece por `traffic.conta_dia`, que alimenta painel, check-in e conversa.
**Se não decidir:** cada tela nova refaz a conta e aumenta a diferença.
A lista proposta está em [Métricas](#metricas).

@sec d4 | D4. Coletor de mídia | - | D4. Onde roda o coletor de mídia | {de} Vale para M2 e M3.
@tab Caminho | Ganha | Custa
A. Serviço próprio, agendado | Controle total, sem mensalidade por conta. Regra no Git e com teste | Manter as versões das duas APIs
B. n8n | Já existe e tem tela | Paginação, releitura de 28 dias e controle de ritmo ficam frágeis. Difícil de testar
C. Conector pago | Sobe mais rápido | Cobra por conta ou volume, e o formato é dele
D. MCP oficial de anúncios | Bom para uma pessoa explorar uma conta | Ruim como fonte: refaz a leitura a cada pergunta e não guarda histórico
**Recomendação: A**, em contêiner pequeno e separado, com três tabelas de controle: conta, última leitura e erro. C serve de ponte se a liberação demorar.
**Se não decidir:** o Google continua semanal e o ritmo de verba dentro da semana continua cego.

@sec d5 | D5. Pasta do cliente | - | D5. Onde mora a pasta do cliente | {de} Vale para B5, B6 e B7.
@tab Caminho | Ganha | Custa
A. Volume do servidor, com Git local por cliente | Rápido para o agente. Histórico e volta de graça | Entrar na cópia de segurança. Um servidor só
B. Um repositório Git remoto por cliente | Histórico, revisão, trabalho fora do Hub | Credencial por repositório e permissão em dois lugares
C. Storage do Supabase | Cópia junto com o banco | Sem edição por trecho. O agente baixa e sobe arquivo inteiro
D. Tabela no banco | Permissão e busca simples | Arquivo binário não cabe bem
**Recomendação: A**, com cópia diária para fora. O caminho no disco usa o **id** do cliente, nunca o nome.
**Se não decidir:** B5, B6 e B7 ficam parados.

@sec d6 | D6. Permissão no banco | - | D6. Permissão no banco | {de} As regras estão escritas no banco e ainda não são usadas pelo servidor.
**Contexto.** São 184 políticas nos 8 schemas. Hoje quem confere a permissão é o código do Hub. O banco pode passar a conferir também.
@tab Caminho | Ganha | Custa
A. Manter a chave de serviço | Nada muda | A conferência fica em um lugar só
B. Papel próprio do Hub, com menos poder | O Hub só faz no banco o que precisa fazer | Um papel, concessões por schema e uma rodada de testes
C. Entrar como a pessoa em cada pedido | O banco confere a carteira | Token por pessoa, alinhar as duas regras de carteira e medir o custo
**Recomendação: B agora, C nas tabelas mais sensíveis depois.** Antes de C, faça a regra do banco dar o mesmo resultado da do código, comparando as duas para todas as pessoas.
**Se não decidir:** segue como está, com a conferência no código.

@sec d7 | D7. Cópia e plano do banco | - | D7. Cópia de segurança e plano do banco | {de} Quanto se pode perder, e em quanto tempo volta.
**Contexto.** O MEMORIA está no plano gratuito: 500 MB e sem cópia automática. Os volumes do Hub também não têm cópia confirmada.
@tab Caminho | Ganha | Custa
A. Plano pago do Supabase | Cópia diária gerida e mais espaço | Mensalidade. Confira o preço atual e os dias de guarda na página deles
B. `pg_dump` diário para fora do servidor | Barato e independente | Você mantém, e precisa testar a restauração
C. Os dois | Cópia gerida e cópia sua | A soma dos dois
**Recomendação: C.** E inclua no mesmo passo os três volumes do Hub, o Postgres do LiteLLM e o do n8n.
**Pronto quando:** você restaurou uma cópia em um projeto vazio e o Hub abriu com ela. Cópia nunca restaurada não conta.
**Se não decidir:** é o maior risco de perda do sistema.

@sec d8 | D8. Quem dispara as agendas | - | D8. Quem dispara as agendas | {de} Vale para B8.
@tab Caminho | Ganha | Custa
A. O próprio Hub, lendo `ops.agendamento` a cada minuto | Tudo em um lugar, com a carteira conferida na hora | Precisa de trava no banco se houver mais de um processo
B. n8n chama `POST /api/wf/jobs` | Aproveita a tela do n8n | A pessoa não cria pela tela do Hub. Mais um lugar para olhar
C. `pg_cron` chama o Hub | O disparo sobrevive ao Hub | Rede entre banco e servidor, e um segredo no banco
**Recomendação: A.** A Sentinela já faz isso para um caso. Troque a trava em arquivo por `update ... where proxima_execucao <= now() returning`.
**Se não decidir:** continua só o que é disparado à mão.

@sec d9 | D9. Publicação e segredos | - | D9. Publicação e segredos | {de} Hoje depende da máquina de quem publica.
@tab Caminho | Ganha | Custa
A. Manter o script e melhorar | Rápido: rodar testes antes, etiqueta com data, volta automática se a saúde falhar | Continua dependendo de uma máquina
B. Integração contínua: teste, imagem em registro, publicação com aprovação | Qualquer pessoa autorizada publica. Volta para qualquer versão | Montagem inicial e segredos guardados no serviço
C. Painel de contêineres que já está no servidor | Já instalado | Precisa dos arquivos do Docker Compose no Git, sem segredos
**Recomendação: A agora, B em seguida.** O código já está inteiro no Git desde 26/12/2026. Falta levar para lá os arquivos do Docker Compose, sem os segredos.
Segredos: um cofre único, um por uso, com data de troca. Nada em arquivo de composição.
Um ambiente de teste com banco separado evita que o primeiro teste de cada mudança seja na produção.
**Se não decidir:** cada publicação continua sendo manual e com um nível de volta.

@sec d10 | D10. Versão das skills | - | D10. Como as skills são versionadas | {de} Mudar um método muda o que a equipe recebe.
@tab Caminho | Ganha | Custa
A. No Git do Hub, publicadas junto | Simples, com revisão e volta | Quem escreve método precisa de alguém que publique
B. No Git, com publicação só da pasta | Vale em 15 segundos, sem reiniciar | Um comando a mais, com conferência de cabeçalho
C. No banco, com tela de edição | Qualquer pessoa autorizada edita | Versão, revisão e teste passam a ser seus
**Recomendação: B.** Guarde em cada resposta o método e a versão usada. Sem isso não dá para saber se uma mudança melhorou ou piorou.
**Se não decidir:** um arquivo trocado no servidor some na próxima publicação.

@sec d11 | D11. Retenção e exclusão | - | D11. Retenção e exclusão | {de} Prazos definidos, quase todos desligados.
@tab Dado | Prazo escrito | Ativo?
`ops.evento_sessao` | 6 meses | **sim, e apaga a partição**
`ops.execucao` | 24 meses | não
`audit.evento` | 36 meses | não
`chat.mensagem` | 60 meses | não
Conversas em disco | nenhum | não
Fluxos, entregas e desenhos em disco | nenhum | não
Peças da Oficina | 120 dias | quando ela subir
**O que decidir:** quanto tempo guardar conversa e entrega, o que acontece quando um cliente sai e quem pode pedir exclusão.
**Recomendação:** confirme se os 6 meses de `ops.evento_sessao` servem antes que a tarefa rode. Para o resto, comece com arquivar em vez de apagar, e escreva a regra de cliente encerrado.
**Se não decidir:** o disco cresce, e um pedido de exclusão vira trabalho manual.

@sec d12 | D12. Entrega é de quem | - | D12. Entrega é da pessoa ou do cliente | {de} Muda quem enxerga.
**Contexto.** `/api/entregas` devolve o que a pessoa criou ou recebeu. No projeto do cliente, a tela filtra por nome de arquivo, e o que um colega fez não aparece.
@tab Caminho | Ganha | Custa
A. Da pessoa, como hoje | Nada muda | O projeto nunca mostra tudo
B. Do cliente, com a pessoa como autoria | Projeto completo | Gravar `cliente_id` em cada entrega e conferir a carteira ao listar e baixar
C. A pessoa escolhe ao salvar | Respeita rascunho | Mais uma pergunta na tela
**Recomendação: B**, com rascunho privado até a pessoa salvar no projeto. As antigas continuam privadas.
**Se não decidir:** o projeto do cliente fica pela metade.

@sec d13 | D13. Carteira aberta ou fechada | - | D13. Carteira aberta ou fechada | {de} Uma escolha, com efeito em tudo.
**Contexto.** O Hub sabe trabalhar dos dois jeitos: a equipe inteira vê todos os clientes, ou cada pessoa vê a própria carteira. A situação atual e a variável estão no anexo.
@tab Caminho | Ganha | Custa
A. Aberta | Ninguém fica sem ver um cliente por erro de cadastro | Toda a equipe vê tudo, também pela IA e pelo MCP
B. Fechada | Cada pessoa vê a própria carteira | Exige atribuição correta. Quem estiver sem cadastro precisa ser corrigido antes
C. Aberta para ver, fechada para gravar | Meio termo | Conferir rota por rota
**Recomendação: B, com ensaio.** O ensaio já existe: `GET /api/carteira/ensaio`, só para administração, mostra quantos clientes cada pessoa veria com a carteira fechada e não muda nada. Corrija quem aparecer com zero ou com "todos" sem dever. Só então ligue.
**Se não decidir:** vale o padrão do código. As políticas do banco (D6) não mudam isso.
