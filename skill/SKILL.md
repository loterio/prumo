---
name: prumo
description: Use em qualquer tarefa não trivial, da classificação ao fechamento, e em toda decisão com dúvida ou controvérsia, inclusive quando o agente apenas diagnostica ou recomenda uma ação.
---

# Prumo

1. **Enquadrar.** Declare o nível e o motivo em uma linha. Use as [cinco perguntas e exemplos](referencias/niveis.md). No nível 1, faça, confira rodando e registre o commit ou a evidência reversível.
2. **Contratar.** Só no nível 3, preencha a [ficha](referencias/ficha.md). Peça uma revisão fresca do desenho a alguém com contexto independente, de preferência outro modelo. Decida uma vez e registre o resultado antes do código. Mantenha a entrada desligada até a prova das invariantes.
3. **Executar.** No nível 2, escreva um plano de cinco linhas, teste e faça uma revisão final com no máximo uma rodada de correção. No nível 3, teste as invariantes da ficha. Use os [moldes](referencias/moldes.md) ao delegar. Se houver superpowers, use sua mecânica para plano, TDD, revisão e handoff. Sem ele, registre o resultado esperado, faça o teste falhar pelo motivo previsto, implemente e confira.
4. **Revisar com contrato.** Aplique o [contrato de revisão](referencias/revisao.md). Aceite “nada bloqueia” e encerre a revisão quando couber.
5. **Aplicar o disjuntor.** A segunda rodada distinta com a mesma classe interrompe as correções do trabalho. Um olhar fresco lê o histórico e decide entre redesenhar e aceitar pela regra de parada. Siga o [registro de rodadas](referencias/disjuntor.md), também no modo leve.
6. **Fechar.** Responda às [três perguntas do handoff](referencias/fechamento.md) com a evidência obtida.

Em diagnóstico, recomendação ou controvérsia sem construção, use o [modo decisão](referencias/decisao.md).
