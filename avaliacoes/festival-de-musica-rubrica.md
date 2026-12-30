![Cabeçalho](../imagens/cabecalho.png)

# Rubrica: avaliação prática de SQL (o festival de música)

## Para que serve

Esta é a grelha da avaliação prática de SQL, o festival de música. Recebes o enunciado na primeira sessão. A grelha diz-te já o que o professor vai ver no teu trabalho e o que distingue cada nível. Não tem consultas nem resultados, porque isso é o que vais construir.

A avaliação faz-se em três sessões. Na primeira, fazes a Parte A e começas a Parte B. Na segunda, acabas a Parte B. Na terceira, recebes o retorno. As perguntas sobre o teu trabalho fazem-se durante a avaliação e na última sessão.

A mesma avaliação conta para duas UFCD:

- a Parte A é a avaliação prática da UFCD 10788, Fundamentos da linguagem SQL;
- a Parte B é a avaliação prática da UFCD 0814, Programação em linguagem SQL avançada.

Cada parte vale 40% da classificação da sua UFCD, e uma não conta para a outra. Se errares na Parte A, a Parte B não desce. Por isso, todos começam a Parte B com as mesmas tabelas, as do esquema base. A nota de cada parte sai dos níveis dos sete critérios dela, todos juntos. É o professor que a decide, sem fórmula.

## O que convém saber antes

Para a Parte A, revê isto:

| Convém saberes | Onde está |
| --- | --- |
| Passar uma regra escrita em português para uma restrição da tabela | [As regras que a base garante](../02-sql-fundamentos/02-ddl-e-integridade.md#parte-2-as-regras-que-a-base-garante) |
| Criar as tabelas por uma ordem que funciona | [A ordem das tabelas segue as chaves estrangeiras](../02-sql-fundamentos/02-ddl-e-integridade.md#a-ordem-das-tabelas-segue-as-chaves-estrangeiras) |
| Prever se a base aceita uma linha, e porquê | [Prever o que a base aceita](../02-sql-fundamentos/02-ddl-e-integridade.md#prever-o-que-a-base-aceita) |
| Ver com um `SELECT` as linhas que vais mudar ou apagar, e usar uma transação | [Mudar e apagar dados](../02-sql-fundamentos/03-dml-e-consultas-com-contexto.md#parte-4-mudar-e-apagar-dados) e [Experimentar sem estragar](../02-sql-fundamentos/03-dml-e-consultas-com-contexto.md#parte-5-experimentar-sem-estragar) |
| Encontrar os valores em falta | [O IS NULL encontra o que não tem valor](../02-sql-fundamentos/03-dml-e-consultas-com-contexto.md#o-is-null-encontra-o-que-não-tem-valor) |
| Juntar tabelas, contar por grupo e prever quantas linhas saem | [As linhas sem par](../02-sql-fundamentos/04-join-e-agregacao-introdutorios.md#parte-2-as-linhas-sem-par) e [Contar e resumir](../02-sql-fundamentos/04-join-e-agregacao-introdutorios.md#parte-3-contar-e-resumir) |
| Passar um valor à consulta como parâmetro, em Python | [Os valores entram como parâmetros](../02-sql-fundamentos/05-integracao-com-o-python.md#parte-2-os-valores-entram-como-parâmetros) |

Para a Parte B, convém saberes:

- escrever uma consulta por partes, com uma CTE ou uma subconsulta;
- classificar linhas com uma função de janela, mesmo com empates;
- fazer uma operação inteira numa transação, que acaba em `COMMIT` ou em `ROLLBACK`;
- explicar o que duas sessões veem uma da outra, com os bloqueios e os níveis de isolamento;
- medir uma consulta antes e depois de criares um índice, e ler o plano.

Nas perguntas e nas pequenas alterações, podem aparecer também [o desenho de um modelo](../02-sql-fundamentos/01-modelo-relacional-e-postgresql.md#o-modelo-desenha-se-antes-das-tabelas), [o `HAVING`](../02-sql-fundamentos/04-join-e-agregacao-introdutorios.md#o-having-escolhe-os-grupos) e as vistas.

## Os níveis

Cada critério tem quatro níveis, descritos por palavras. Os critérios não têm pesos, e nenhum nível corresponde a uma nota certa.

| Nível | Quer dizer |
| --- | --- |
| Não demonstrado | O trabalho entregue ainda não mostra esta competência, ou mostra um erro que a impede, mesmo com os exemplos do enunciado |
| Com apoio | A competência aparece no caso habitual, mas falha os limites (linhas a mais ou a menos, valores em falta, casos sem dados), ou só apareceu depois de uma ajuda do professor que foi além de esclarecer o enunciado |
| Funcional | A competência aparece completa e sem ajuda, nos casos esperados e nos limites relevantes, e o trabalho mostra que verificaste o que fizeste |
| Autónomo | Além de funcional, explicas as tuas escolhas e os limites da tua solução, e consegues adaptá-la a um requisito novo, sem sair da matéria dada |

"Não demonstrado" quer dizer que desta vez não o mostraste, e não que não sejas capaz.

## Como se decide o nível

Para decidir o nível de um critério, o professor olha para tudo o que fizeste, e não faz uma média. Não contam a quantidade de texto, a apresentação nem a rapidez.

| Se isto acontecer | O que muda para ti |
| --- | --- |
| Pedes que te esclareçam o enunciado | Nada |
| O professor dá-te uma ajuda maior do que essa, mesmo que seja só uma pista | O critério fica, no máximo, em "com apoio" |
| Precisas do esquema base na A1, a tarefa das tabelas | O critério "Esquema e integridade" fica, no máximo, em "com apoio", e conta o que tinhas feito até aí. Os outros critérios da Parte A não mudam |
| Uma consulta não corre, mas explicas bem o que ela devia fazer | A explicação conta. A consulta não conta como verificada |
| Escreves um resultado que não copiaste do `psql` | Esse resultado não prova que a consulta funciona |
| Deixas uma tarefa a meio | Conta o que lá está |
| Não há nada no teu trabalho sobre um critério | Fica em "não demonstrado", com a nota de que não havia nada para ver. Não conta como um erro |
| Não consegues explicar nem alterar o código que entregaste | O professor marca outra conversa, só contigo, antes de contar com esse código. Se também aí não o souberes explicar, decide o nível com o que viu |

O esquema base que todos recebem no início da Parte B não mexe na tua Parte A, que conta tal como a entregaste.

Na Parte B, os tempos e os planos são os do teu computador, e não há números certos. Conta se mediste como o enunciado pede e se a tua conclusão bate com o que mediste.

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

## Nova oportunidade

Na terceira sessão, o professor diz-te o nível de cada critério e, numa frase, o que ainda te falta mostrar. O que ele regista sobre o teu trabalho, com a ajuda que te deu, fica no sistema da escola, e nunca no repositório.

Se não demonstrares um critério, o professor decide, caso a caso, como o podes recuperar, conforme a tua situação.

![Rodapé](../imagens/rodape.png)
