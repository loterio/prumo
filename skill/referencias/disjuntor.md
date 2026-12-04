# Disjuntor de rodadas

Use um identificador estável por trabalho de nível 2 ou 3. No modo leve, anote na ficha ou no histórico a mesma sequência de rodadas, classes, decisões e despachos.

Com as travas instaladas, execute o arquivo `prumo_rodadas.py` em `~/.prumo/travas` (no macOS ou Linux, use `python3`).

```text
python prumo_rodadas.py abrir filtro --nivel 3 --ficha contrato.md
python prumo_rodadas.py decisao filtro --texto "Revisão independente concluída. A ficha cobre a retomada."
python prumo_rodadas.py rodada filtro --rodada L --classe apagar-tag --classe cota-desfaz --achado "A retomada duplicou o efeito."
python prumo_rodadas.py status filtro
python prumo_rodadas.py listar
```

Cada chamada a `rodada` sem nome cria uma rodada nova. Para complementar ou repetir o registro da mesma rodada, informe sempre o mesmo nome com `--rodada`. Nomes explícitos distinguem maiúsculas de minúsculas e não começam com #. Classes ignoram caixa, espaços nas pontas e diferenças de composição Unicode. Repita `--classe` para informar várias.

Uma classe vista em dois nomes de rodada distintos do mesmo trabalho arma o disjuntor para **todas** as correções. Repetir o mesmo par classe e rodada não conta novamente. O despacho consulta as ocorrências registradas, sem contar a si próprio como rodada.

Pare e peça uma leitura fresca do histórico. Depois registre, por exemplo, `decisao filtro --texto "Redesenhar a identidade antes de retomar, conforme a revisão."` Uma decisão posterior ocupa posição maior na lista de eventos que a ocorrência que armou o disjuntor. O relógio não participa. A decisão libera o encaminhamento e preserva o histórico: outra rodada inédita com classe já vista torna a armar. Se a decisão for aceitar pela regra de parada, feche o trabalho.

Os registros ficam em `~/.prumo/trabalhos/<id>.json`. Com `PRUMO_HOME`, ficam em `<PRUMO_HOME>/trabalhos`.
