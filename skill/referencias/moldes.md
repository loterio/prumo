# Pedidos a subagentes

Comece na primeira linha. Substitua os valores e deixe uma linha vazia entre o cabeçalho e o corpo. Use o nível real. Omita `trabalho` apenas no nível 1. Cole o contrato ou critério relevante no próprio pedido.

## Implementar

```text
tipo: implementar
nivel: 2
trabalho: <id>

Entregue <comportamento> no escopo <arquivos ou fluxo>. Siga <plano ou ficha>. Demonstre <teste ou evidência> e relate o que ficou de fora.
```

## Implementar uma peça

Use um checkout por peça e despache em paralelo quando os contratos estiverem fechados e os arquivos forem exclusivos.

```text
tipo: implementar
nivel: 3
trabalho: <id>

Implemente <peça> no checkout <checkout da peça>. Dono <responsável>.
Receba <entrada> e entregue <saída>. Edite apenas <arquivos exclusivos>.
Rode <teste da peça> e devolva a evidência para a solda <teste de integração das peças reunidas>.
```

## Corrigir

Nunca peça “corrija estes N achados”. Identifique a causa comum e a regra violada.

```text
tipo: corrigir
nivel: 2
trabalho: <id>
rodada: <nome>
classe: <classe estável>
invariante: <regra ou critério explícito do plano>

Reproduza <cenário dentro do modelo> com <efeito observado>. Corrija a causa e apresente a prova. Compare com as rodadas anteriores.
```

## Revisar

```text
tipo: revisar
nivel: 2
trabalho: <id>

Confira <resultado> contra <invariantes da ficha ou critério explícito do plano>. Para bloquear, cite regra violada, cenário dentro do modelo, efeito real e classe, indicando se ela já ocorreu e em qual rodada. “Nada bloqueia” é válido. Separe sugestões.
```

## Desenho

```text
tipo: desenho
nivel: 3
trabalho: <id>

Leia a ficha e o histórico das rodadas com contexto independente. Faça uma única revisão do desenho. Explique a causa das repetições, confira identidade e modelo de ameaça. Recomende redesenhar ou aceitar pela regra de parada. Registre a decisão antes de retomar.
```

## Pesquisa

```text
tipo: pesquisa
nivel: 2
trabalho: <id>

Investigue <pergunta delimitada>. Traga evidências, fontes e dúvidas restantes para quem decide.
```

## Livre

```text
tipo: livre
nivel: 2
trabalho: <id>
motivo: <por que os outros moldes não atendem>

Entregue <resultado> dentro de <limites>. Mostre <evidência>.
```

Para correção de achados, use o molde de corrigir. O motivo de um pedido livre fica no registro do trabalho.
