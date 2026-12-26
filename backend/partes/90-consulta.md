@sec ordem | Ordem sugerida | Consulta | Ordem sugerida | Cada linha pode ir ao ar sozinha. As da mesma etapa podem andar juntas.
@tab Etapa | Entrega | Depende de | Por que agora
1 | Cópia de segurança do banco e dos volumes ([D7](#d7)) | nada | É o único risco sem volta
1 | Arrumar os modelos do gateway e fixar a versão ([Pote](#pote), passos 1 e 2) | nada | Hoje a IA depende de um provedor só
1 | Arquivos do Docker Compose no Git, sem segredos ([D9](#d9)). O código já está lá | nada | Sem isso ninguém reproduz o sistema
1 | Corrigir ou desligar as duas rotinas do servidor ([Rotinas](#rotinas)) | nada | Falham todos os dias
2 | Chaves separadas, teto e identificação da pessoa ([Pote](#pote), passos 3 a 5) | etapa 1 | Dá medição e controle
2 | [B1](#b1) | nada | Destrava as telas
2 | [M1](#m1) | nada | O número passa a bater em todas as telas
2 | Pedidos de acesso na Meta e no Google | conta administradora | Leva tempo de calendário
3 | [D1](#d1) e [B2](#b2) | D1 | Trabalho em equipe no projeto
3 | [D3](#d3), primeira tabela de métricas | nada | Velocidade e um número só
3 | [B8](#b8) | D8 | Rotinas criadas pela própria equipe
4 | [M2](#m2) e [M3](#m3), em paralelo com a carga atual | acesso liberado, D4 | Dado oficial e diário
4 | [B5](#b5), depois [B7](#b7) | D5 | Contexto do cliente em arquivos
4 | [B9](#b9) | etapa 2 | A tela do pote
5 | [B6](#b6), depois [M4](#m4) | B5, M2 e M3 estáveis | Os dois maiores

@sec conferir | Lista de conferência | - | O que conferir primeiro | O que não dá para saber lendo o código.
@tab Conferir | Como | Por que
Tarefas de `pg_cron` existem | Consulta em [Modelo de dados](#modelo) | Sem a extensão, a migração segue calada
O que a função de consulta da IA faz | Está no anexo | A consulta da IA depende dela, e a definição não está no Git
Limite de linhas da API nos dois projetos | Supabase, Settings, API | Leituras de 5.000 linhas podem voltar com 1.000
Horário e dono de cada carga no DADOS | n8n e Pipefy | Ninguém sabe dizer pelo repositório quando o dado chega
Quanto do limite de 500 MB já foi usado | `select pg_size_pretty(pg_database_size(current_database()));` | Banco gratuito para de gravar quando enche
Cópia dos volumes instalada | Tarefas agendadas do servidor | O script existe, mas aponta para o contêiner antigo e não cobre `entregas`
Teto da chave do Hub no LiteLLM | Painel do LiteLLM | Não consegui ler com a própria chave
O DeepSeek enxerga imagem | Mandar uma imagem com texto e pedir a leitura | A leitura de imagem depende só dele hoje
A limpeza automática do Docker poupa `hubia:anterior` | Ler a regra da tarefa | É a única volta da publicação
Prazo de 6 meses em `ops.evento_sessao` | `select * from app.retencao;` | Apaga partição de verdade
Uso real do Qdrant e do contêiner Python | Quem montou o servidor | Podem ser desligados
Anexo de segurança | Pedir a quem mandou este manual | Tem o que não cabe em página pública

@sec glossario | Glossário | - | Glossário | As palavras que aparecem o tempo todo.
@dl
Agente :: Uma persona com área definida e métodos próprios. Não é um processo separado.
Método, ou skill :: Arquivo de texto que ensina a fazer um tipo de trabalho. Um por função.
Fluxo, ou trabalho :: Execução longa com etapas e revisão. No código, `job`.
Execução, ou run :: Uma rodada de rotina antiga, gravada em `routine_runs`.
Sofia :: A assistente geral da conversa.
JEV :: Quem recebe o pedido no Estúdio. Decide se a arte sai na mesa ou se quem faz é um especialista.
Perfil :: O jeito de pensar de cada especialista na conversa. Fica em `modules/perfis.js`.
Mesa :: A área de criação do Estúdio, com várias artes editáveis lado a lado.
Oficina :: O serviço que desenha artes e monta vídeos.
Gateway :: A palavra aparece com dois sentidos. O nginx, que recebe as pessoas, e o LiteLLM, que recebe os pedidos de IA. Neste manual, "gateway de IA" ou "LiteLLM" é sempre o segundo.
MEMORIA :: O banco do Hub. Em documentos antigos, PROD.
DADOS :: O banco alimentado por n8n e Pipefy. Em documentos antigos, Ops.
Ponte :: Visão no MEMORIA com o nome e as colunas antigas.
Carteira :: Os clientes que uma pessoa atende.
MCP :: O protocolo que liga um agente de IA a ferramentas de outro sistema.
SSE :: Resposta HTTP que chega aos pedaços, usada para o texto ao vivo.
Apelido :: Nome que o Hub usa no LiteLLM no lugar do modelo de verdade.
Chave virtual :: Chave criada no LiteLLM, com teto e limite. Não é a chave do provedor.
ROPRE :: O formato de check-in da casa: ritual, onde paramos, resultado, próximas oportunidades e execução.
FCA :: Fato, causa e ação.
