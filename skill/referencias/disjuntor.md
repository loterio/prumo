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

Com as travas, o despacho de correção testa a rodada e as classes do cabeçalho (separadas por vírgula) e registra a rodada junto com o despacho aceito. Se uma classe se repetir em outra rodada desde a última decisão, o hook recusa a correção inteira e preserva o registro. Repetir o mesmo par classe e rodada conta uma vez.

Pare e peça uma leitura fresca do histórico. Para retomar, registre a decisão com `decisao` e reenvie o despacho. O revisor ou orquestrador também pode usar `rodada` para guardar achados de revisão. Uma classe registrada pela CLI em uma rodada inédita que repete a classe de uma rodada anterior bloqueia **todas** as correções até uma decisão posterior. Se a decisão for aceitar pela regra de parada, feche o trabalho.

Os registros ficam em `~/.prumo/trabalhos/<id>.json`. Com `PRUMO_HOME`, ficam em `<PRUMO_HOME>/trabalhos`.
