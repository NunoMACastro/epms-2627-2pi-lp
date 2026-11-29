![Cabeçalho](../imagens/cabecalho.png)

# Rubrica: avaliação prática de SQL (o festival de música)

## Para que serve

Esta é a grelha da avaliação prática de SQL, o festival de música, cujo enunciado recebes na primeira sessão da avaliação. Diz-te, antes da avaliação, o que vai ser observado no teu trabalho e o que distingue cada nível. Não diz qual é a consulta certa nem qual é o resultado, porque isso é o que tens de construir. Por isso não tem respostas, consultas nem resultados.

A avaliação é a avaliação prática de duas UFCD ao mesmo tempo, e cada parte vale 40% da classificação da sua UFCD. A Parte A é descrita pelos sete critérios da UFCD 10788, Fundamentos da linguagem SQL. A Parte B é descrita pelos sete critérios da UFCD 0814, Programação em linguagem SQL avançada. Uma parte não conta para a outra. Um erro na Parte A não baixa a Parte B, e é por isso que todos começam a Parte B com o mesmo esquema base. A classificação de cada UFCD sai do conjunto dos níveis da sua parte, pelo juízo do professor, sem fórmula.

## Os níveis

Cada critério tem quatro níveis, descritos por palavras. Os critérios não têm pesos entre si, e os níveis não se convertem automaticamente numa nota.

| Nível | Quer dizer |
| --- | --- |
| Não demonstrado | O trabalho entregue ainda não mostra esta competência, ou mostra um erro que a impede, mesmo com os exemplos do enunciado |
| Com apoio | A competência aparece no caso habitual, mas falha os limites (linhas a mais ou a menos, valores em falta, casos sem dados), ou só apareceu depois de uma ajuda do professor que foi além de esclarecer o enunciado |
| Funcional | A competência aparece completa e sem ajuda, nos casos esperados e nos limites relevantes, e o trabalho mostra que verificaste o que fizeste |
| Autónomo | Além de funcional, explicas as tuas escolhas e os limites da tua solução, e consegues adaptá-la a um requisito novo, sem sair da matéria dada |

Os níveis descrevem o que se observou e não são notas. "Não demonstrado" quer dizer que desta vez não se viu, e não que não sejas capaz.

Um nível aplica-se assim.

- O nível de cada critério sai do conjunto das evidências, e não da média delas, nem da quantidade de texto, da apresentação ou da rapidez. Uma tarefa a meio é descrita pelo que mostra.
- Funcional quer dizer sem ajuda. Uma ajuda do professor que vá além de esclarecer o enunciado, mesmo uma só pista, põe o critério, no máximo, em com apoio.
- Um erro de sintaxe não esconde o raciocínio: uma explicação certa conta, mesmo que a consulta não tenha corrido. Mas uma consulta que não correu não pode ser descrita como verificada. Um resultado que não foi copiado do psql não conta como evidência de que a consulta funciona.
- Um critério sem evidência nenhuma fica em não demonstrado, com a nota de que não houve evidência, e não como um erro.
- Se não conseguires explicar nem alterar o código que entregaste, o professor marca uma nova verificação, individual, antes de usar essa evidência. Se a nova verificação também não mostrar que sabes explicar o teu código, o professor decide o nível desse critério com o que viu.
- Quem precisou do esquema base durante a tarefa A1 fica, no critério Esquema e integridade, no máximo em com apoio. O esquema base é uma ajuda que vai além de esclarecer o enunciado. O nível sai do que tinha feito até aí. Os outros critérios da Parte A são descritos normalmente, porque o esquema base não resolve as outras tarefas. O esquema base que todos recebem no início da Parte B não muda a descrição da Parte A, que é avaliada tal como foi entregue.
- Na Parte B, as medições e os planos são os do teu computador, e por isso não há números certos a acertar. O que se observa é se mediste da forma pedida e se a conclusão bate com o que mediste.

## Os critérios

### Parte A: os critérios da UFCD 10788, Fundamentos da linguagem SQL

| Critério | Não demonstrado | Com apoio | Funcional | Autónomo |
| --- | --- | --- | --- | --- |
| Esquema e integridade | As tabelas não aceitam os dados de exemplo, ou faltam as chaves primárias e estrangeiras, e não relacionas as regras do festival com as restrições | As tabelas aceitam os dados e têm chaves primárias e estrangeiras, mas falta a restrição de alguma regra, ou uma restrição é mais apertada do que a regra. Também ficas aqui se só chegaste às tabelas com o esquema base, ou se, nas previsões, acertas as inserções que a tabela decide sozinha e falhas a que depende dos dados que já lá estão | Cada regra de 1 a 8 tem uma restrição que a faz cumprir, sem restrições que as regras não pedem. As tabelas são criadas por uma ordem que funciona. Prevês bem as quatro inserções, com a regra e a restrição certas, e confirmas no psql | Além disso, explicas um limite do teu esquema, uma situação que as restrições não apanham para além da lotação, que o enunciado deixa para a Parte B, e porquê |
| Inserir, alterar e apagar dados | Uma das alterações não foi feita, ou mudou linhas que não devia, e não conferiste o resultado | As três alterações estão feitas, mas a condição do atraso apanha linhas a mais ou a menos, ou identifica as linhas por números escritos à mão em vez de uma condição; ou o cancelamento não está numa transação | A atuação nova fica ligada ao artista e ao palco certos; a condição do atraso traduz a regra e muda o número de linhas que o `SELECT` mostrou; o cancelamento apaga as duas linhas numa transação, pela ordem que as chaves estrangeiras permitem | Além disso, explicas o que aconteceria com outra ordem ou sem a transação, ou adaptas uma das alterações a outro dia ou palco sem mudar a lógica |
| Consultas, número de linhas e valores em falta | As consultas não correm, ou respondem a outra pergunta | As consultas correm, mas alguma tem linhas a mais ou a menos, ou contagens que não batem com a contagem à mão, ou trata o valor em falta como um valor comum | As três consultas dão o resultado certo, com o número de linhas a bater com a contagem à mão, incluindo os casos sem linhas relacionadas e os artistas com o género por definir, e pela ordem pedida | Além disso, explicas com um caso dos dados porque é que outra forma de juntar as tabelas ou de contar daria um número diferente |
| Consulta parametrizada em Python | O programa não corre; ou junta o nome ao texto do SQL em vez de o passar como parâmetro; ou tem uma palavra-passe escrita no código | O programa corre e dá o resultado certo para um nome comum, mas falha algum dos três nomes pedidos; ou a explicação do código errado fica a meio, só com o erro ou só com o perigo | A consulta usa o mecanismo de parâmetros do psycopg, com o valor enviado à parte; os três nomes dão o resultado certo; explicas o que o apóstrofo faz ao código errado e dás um exemplo concreto do perigo | Além disso, dizes o que o parâmetro protege e o que não protege, ou explicas porque é que a ligação sem palavra-passe no código é mais segura |
| Verificação | Afirmas que funciona sem evidência: faltam as contagens, as previsões ou os resultados copiados do psql | Executas os exemplos e copias os resultados, mas as previsões foram escritas depois, ou não investigas quando um resultado não bate com a previsão | Escreves as previsões antes de correr, confirmas as contagens dos dados, usas o `SELECT` antes de alterar e, quando uma previsão falha, registas o que aconteceu e encontras a causa | Além disso, propões um caso que apanharia um erro que os dados de exemplo não mostram, ou explicas o que as tuas verificações não garantem |
| Organização e legibilidade | Não se percebe que SQL responde a que tarefa, e não consegues explicar o que cada parte faz | Os blocos estão identificados, mas há repetição evitável, colunas calculadas sem nome ou uma formatação que dificulta a leitura | Cada bloco tem o comentário da tarefa; o SQL lê-se bem, com palavras-chave escritas sempre da mesma maneira, nomes curtos e claros para as tabelas e nomes para as colunas calculadas; a função Python faz o que lhe é pedido e mais nada | Além disso, comparas duas formas de escrever a mesma consulta e escolhes a mais clara, sem complexidade inútil |
| Explicação individual | Não relacionas o teu código com o resultado | Descreves os passos, mas dependes de pistas, ou não consegues fazer a alteração pedida sem ajuda | Explicas porque escreveste o que escreveste e fazes a pequena alteração pedida, sem ajuda | Além disso, generalizas para um caso novo, dizes os limites da tua solução e reconheces o que não sabes |

### Parte B: os critérios da UFCD 0814, Programação em linguagem SQL avançada

| Critério | Não demonstrado | Com apoio | Funcional | Autónomo |
| --- | --- | --- | --- | --- |
| Consultas compostas | A consulta não corre, ou não compara o público de cada artista com uma média | A consulta usa uma CTE ou uma subconsulta e corre, mas a média ou o público estão calculados sobre um conjunto diferente do pedido, e o resultado tem artistas a mais ou a menos | O resultado está certo, com a média calculada sobre os artistas do festival, incluindo os que têm público 0, e o valor da média está escrito | Além disso, explicas que conjunto diferente daria outra média e outro resultado, ou escreves a consulta com CTE e com subconsulta e dizes qual é mais clara, e só dizes que uma é mais rápida se a mediste |
| Funções analíticas | Não usas uma função de janela, ou a classificação não recomeça em cada dia | Usas uma função de janela que recomeça em cada dia, mas os empatados ficam com lugares diferentes, ou falta um artista do dia, ou o público de um artista com duas atuações no mesmo dia aparece partido | A classificação está certa nos três dias, com os empatados no mesmo lugar, todos os artistas de cada dia e o público somado por artista. Respondes certo às duas perguntas da B2, sobre o lugar de um artista com a função que usaste e com a outra | Além disso, justificas a escolha da função pelo que a classificação quer dizer, e adaptas a consulta a outra divisão, por exemplo por palco, sem a reescrever de raiz |
| Transação | A venda não está numa transação, ou regista o bilhete mesmo sem lugar, ou a base de dados fica diferente depois de uma venda recusada | A venda funciona num dos dois casos e falha o outro; ou a decisão de haver lugar usa um número escrito à mão ou é tomada fora da transação; ou o registo do que o psql respondeu está incompleto | A venda é uma transação que decide com o que a base de dados mostra nesse momento. No caso com lugar acaba em `COMMIT` e a contagem sobe um. No caso esgotado acaba em `ROLLBACK` e a contagem não muda. O registo mostra a resposta a cada instrução | Além disso, explicas o que acontece se uma instrução falhar a meio da transação, e o que a transação garante e o que não garante sozinha |
| Concorrência, isolamento e esperas entre sessões | Não fizeste a experiência das duas sessões, ou registaste-a sem seguir os passos, e não explicas o resultado | Fizeste a experiência e registaste-a, mas a explicação não liga o resultado ao que cada sessão via; ou a correção da venda não foi experimentada outra vez; ou a resposta sobre o isolamento fica a meio | O registo está completo, incluindo as esperas. A venda final impede dois bilhetes pelo último lugar, e uma experiência mostra-o. A explicação diz o que cada sessão via em cada passo. Identificas o nível de isolamento usado e dizes o que muda em `SERIALIZABLE`, incluindo o que o programa teria de fazer | Além disso, discutes as esperas da tua solução: que vendas ficam à espera umas das outras e quais não, e porque é que isso importa numa bilheteira com muitas atuações |
| Índice, plano e medição | Não mediste, ou dizes que ficou mais rápido sem planos nem tempos | Mediste antes e depois, mas sem o contexto, com menos de três medições de cada lado, ou sem confirmar que o resultado se manteve; ou a justificação fica pelos tempos, sem o plano nem a proporção de linhas | O contexto está registado; há três medições antes e três depois; o resultado é igual nos dois lados; identificas a mudança no plano; a justificação usa a proporção das linhas que a consulta procura na tabela; dizes um custo do índice | Além disso, distingues o custo estimado do tempo medido, discutes a variação entre medições e dás uma situação concreta em que este índice não compensaria ou não seria usado |
| Organização e legibilidade | Não se percebe que SQL responde a que tarefa, e não consegues explicar o que cada parte faz | Os blocos estão identificados, mas há repetição evitável, colunas calculadas sem nome ou uma formatação que dificulta a leitura | Cada bloco tem o comentário da tarefa; as consultas compostas leem-se por partes, com nomes que dizem o que cada parte calcula; a transação tem o princípio e o fim à vista | Além disso, comparas duas formas de escrever a mesma consulta e escolhes a mais clara, sem complexidade inútil |
| Explicação individual | Não relacionas o teu código com o resultado | Descreves os passos, mas dependes de pistas, ou não consegues fazer a alteração pedida sem ajuda | Explicas porque escreveste o que escreveste e fazes a pequena alteração pedida, sem ajuda | Além disso, generalizas para um caso novo, dizes os limites da tua solução e reconheces o que não sabes |

## O que se observa

### Parte A

| Critério | Onde se observa | O que se observa |
| --- | --- | --- |
| Esquema e integridade | Tarefas A1 e A2 | As quatro tabelas, as restrições que traduzem as regras do festival, a carga dos dados de exemplo e as previsões das quatro inserções |
| Inserir, alterar e apagar dados | Tarefa A4 | A atuação inserida, a condição do atraso com o número de linhas, e o cancelamento numa transação |
| Consultas, número de linhas e valores em falta | Tarefa A3 | As três consultas, o número de linhas e as contagens de cada uma, e o tratamento do género por definir |
| Consulta parametrizada em Python | Tarefa A5 | A função completa, os três nomes experimentados e a explicação do código errado |
| Verificação | Tarefas A1 a A5 | As contagens dos dados, as previsões escritas antes de correr, o `SELECT` antes de alterar, e o que fizeste quando um resultado não bateu certo |
| Organização e legibilidade | `parte-a.sql`, `consulta_festival.py` e ficheiro de respostas | Os blocos identificados por tarefa, o SQL legível e a função com a responsabilidade pedida |
| Explicação individual | Perguntas e alteração da Parte A | As respostas sobre o teu próprio trabalho e a pequena alteração feita à frente do professor |

### Parte B

| Critério | Onde se observa | O que se observa |
| --- | --- | --- |
| Consultas compostas | Tarefa B1 | A consulta com CTE ou subconsulta, o resultado e o valor da média |
| Funções analíticas | Tarefa B2 | A classificação de cada dia, os empatados e as respostas sobre as duas funções de janela |
| Transação | Tarefa B3 | A venda, as duas execuções e o registo do que o psql respondeu |
| Concorrência, isolamento e esperas entre sessões | Tarefa B4 | O registo das duas sessões, a explicação, a correção da venda quando foi precisa e a resposta sobre o isolamento |
| Índice, plano e medição | Tarefa B5 | O contexto, as seis medições, a hipótese, o resultado comparado e a conclusão com o custo do índice |
| Organização e legibilidade | `parte-b.sql` e ficheiro de respostas | Os blocos identificados por tarefa e o SQL legível |
| Explicação individual | Perguntas e alteração da Parte B | As respostas sobre o teu próprio trabalho e a pequena alteração feita à frente do professor |

Em ambas as partes, a ordem das previsões e dos resultados vê-se nos ficheiros de respostas. Cada previsão está escrita ao lado do que o psql respondeu, e as previsões que falharam ficam, com o que aconteceu.

## Relação com o módulo

Cada critério observa competências do módulo respetivo, tal como o referencial as descreve.

### Parte A, UFCD 10788

- Esquema e integridade observa a competência de criar tabelas com os tipos e as restrições adequados, e a de explicar a ordem de criação por causa das chaves estrangeiras. Observa também a competência de provocar violações das restrições e perceber que se aplicam a qualquer inserção. E observa a de relacionar tabela, linha, coluna, tipo, chaves e NULL com o domínio.
- Inserir, alterar e apagar dados observa a competência de inserir dados que respeitam as restrições. Observa também a competência de antecipar as linhas que um `UPDATE` abrange e as que um `DELETE` abrange, com a transação que se desfaz.
- Consultas, número de linhas e valores em falta observa a competência de formular consultas para perguntas concretas e conferir filtros e o número de linhas. Observa também a competência de construir condições com operadores e `IS NULL`, e a de ordenar resultados.
- Consulta parametrizada em Python observa a competência de executar uma consulta parametrizada a partir de Python, e a de distinguir o comando, os parâmetros e os resultados.
- Verificação observa a competência de prever e conferir o que um comando abrange antes de o executar, e a de conferir o número de linhas.
- Organização e legibilidade observa a competência de ler e escrever SQL explícito.
- Explicação individual confirma as competências dos outros critérios.

### Parte B, UFCD 0814

- Consultas compostas observa a competência de escrever SQL legível, conferindo o número de linhas e os resultados, com uma CTE ou uma subconsulta. A parte da consulta parametrizada não se observa nesta consulta.
- Funções analíticas observa a competência de construir classificações conservando as linhas, com funções de janela, incluindo os empates e as partições. Observa também a competência de comparar o resultado com um agrupamento. As funções que comparam com a linha anterior ou seguinte não se observam.
- Transação observa a competência de implementar uma operação de negócio atómica em SQL e a de demonstrar o `COMMIT`, a falha e o `ROLLBACK`.
- Concorrência, isolamento e esperas entre sessões observa a competência de executar operações concorrentes em duas sessões, com uma sequência que se repete, e a de explicar a estratégia de consistência. Observa também a competência de comparar níveis de isolamento e a de identificar a operação que espera e porquê.
- Índice, plano e medição observa a competência de medir uma consulta correta, formular uma hipótese de melhoria, comparar planos e tempos repetidos e justificar os custos. Observa também a competência de escolher um índice a partir da consulta e da proporção de linhas que ela procura. E observa a de ler os planos de execução e distinguir estimativas de tempos medidos.
- Organização e legibilidade observa a competência de escrever SQL legível.
- Explicação individual confirma as competências dos outros critérios.

O desenho da base observa-se numa pergunta da conversa, e o agrupamento com condição (`HAVING`) e as vistas em pequenas alterações. O Transact-SQL e as consultas hierárquicas observam-se nas verificações formativas de cada tema, sem nota.

## Nova oportunidade

Para cada critério, o professor regista a evidência observada, a ajuda dada, o nível e o passo seguinte. Esse registo fica no sistema da escola, e nunca no repositório. Na terceira aula, recebes o retorno de cada critério, com o nível e uma frase sobre o que falta mostrar.

Se não demonstrares um critério, o professor decide, caso a caso, como o podes recuperar, conforme a tua situação.

![Rodapé](../imagens/rodape.png)
