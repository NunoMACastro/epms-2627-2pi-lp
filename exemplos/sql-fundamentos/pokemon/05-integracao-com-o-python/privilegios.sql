-- privilegios.sql: o que o ginasio_app, o utilizador dos programas em Python, pode fazer
-- na base ginasio. Corre-se no psql, como postgres, ligado à base ginasio, com
-- \i privilegios.sql, depois do esquema.sql e do dados.sql: o esquema apaga as tabelas,
-- e os privilégios desaparecem com elas.

-- Os programas leem as espécies, os treinadores e os Pokémon. O UPDATE do vitoria.py
-- lê os combates, no WHERE, para encontrar o combate, e por isso também precisa do SELECT.
GRANT SELECT ON especies, treinadores, pokemons, combates TO ginasio_app;

-- O captura.py acrescenta Pokémon.
GRANT INSERT ON pokemons TO ginasio_app;

-- O vitoria.py muda as medalhas dos treinadores e o vencedor dos combates.
GRANT UPDATE ON treinadores, combates TO ginasio_app;
