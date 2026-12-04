# Prumo: ficha de desenho (v0.1)

Nome provisório: `prumo` (de "estar no prumo"). O Fabio vai batizar; renomear antes de abrir o repositório custa pouco.

## Problema

Agentes de IA geram muito movimento e pouca execução quando:
- recebem pedidos que premiam movimento ("corrija estes N achados", "ache mais");
- ninguém tem a pergunta "por que isso continua aparecendo?";
- as lições ficam em nota e não viram trava.

Caso de origem (04/12/2026): 7 rodadas de correção e revisão no mesmo ponto. A causa era de desenho (pedido sem identificador). O modelo de ameaça só foi escrito na 6ª rodada. Um revisor de desenho fresco achou em minutos o que seria a 8ª. Cerca de 60% do custo foi retrabalho. O relato completo, sem dado de cliente, fica em `docs/origem.md`.

## O que o Prumo é

Uma skill única de **precisão**: pensar o mínimo necessário no momento certo, para não refazer. Ela cobre o ciclo inteiro de uma entrega e se apoia em skills de mecânica que já existam, como o superpowers (planos, TDD, revisão, handoff), sem reescrevê-las.

Ciclo:
1. **Enquadrar.** Toda tarefa recebe nível 1, 2 ou 3, com o motivo em uma linha.
2. **Contratar (só nível 3).** Uma página com as regras que o resultado precisa garantir (3 a 7 invariantes), a identidade de toda operação repetível, o modelo de ameaça (o que está fora) e a regra de parada. Uma revisão fresca do desenho, feita por outro modelo, e depois decide.
3. **Executar.** Com a mecânica existente. Os pedidos a subagentes usam os moldes.
4. **Revisar com contrato.** Achado só bloqueia se trouxer a invariante violada, um cenário dentro do modelo e o efeito real, e se disser se é da mesma classe de uma rodada anterior. "Nada bloqueia" é um resultado válido.
5. **Disjuntor.** Na 2ª rodada com achado da mesma classe ou no mesmo módulo, o trabalho para. Um olhar fresco lê o histórico, não o diff, e a saída é redesenhar ou aceitar pela regra de parada.
6. **Fechar.** O handoff responde a três perguntas: o nível estava certo? Houve lição repetida? Qual mecanismo nasceu dela (teste, trava, checagem) ou "nenhum"?

**Modo decisão**, para agentes que não constroem (CTO diagnosticando, Solito, CMO): diante de dúvida ou controvérsia, separar fato conferido de suposição, dizer se a ação se desfaz e quem decide, e agir no menor passo reversível. São as mesmas perguntas do nível 3, aplicadas a uma ação.

## Níveis

| Nível | Critério objetivo | Exige |
|---|---|---|
| 1 | Desfaz com um comando, sem estado gravado e sem efeito no ar | Fazer, conferir rodando e commit. |
| 2 | Comportamento novo, reversível por revert | Plano de 5 linhas, testes, uma revisão no fim e no máximo uma rodada de correção. |
| 3 | Um "sim" em qualquer das cinco perguntas | Ficha, uma revisão fresca, testes das invariantes, revisão com contrato, disjuntor e entrada desligada até a prova. |

As cinco perguntas do nível 3:
1. Há estado gravado por mais de um processo, ou que precisa sobreviver a uma queda?
2. A ação não se desfaz (apagar, publicar, migration, dinheiro, nota fiscal)?
3. O código age sozinho no ar?
4. Fala com gente de fora (cliente)?
5. Mexe em credencial ou permissão?

Na dúvida entre 1 e 2, é 1. Tocou caminho crítico declarado no repo, é 3. O desenho tem teto de uns 15% do esforço estimado.

## Produto em dois níveis de instalação

- **Leve (só texto, qualquer agente):** `SKILL.md` com as referências, mais um cartão de 8 linhas para colar no CLAUDE.md, no AGENTS.md ou nas instruções do Hermes. A instalação é copiar os arquivos ou rodar um comando.
- **Travas (opcional, Claude Code e repositórios):**
  - `prumo-despacho`: hook PreToolUse em `Agent` e `mcp__*delegate_task*`. Exige a primeira linha `tipo: implementar|corrigir|revisar|desenho` e recusa "corrigir" sem rodada, classe e invariante.
  - `prumo-rodadas`: CLI que registra rodadas por trabalho e por classe num arquivo do repo e diz se o disjuntor disparou.
  - `prumo-critico`: checagem para CI ou pre-push que exige a ficha quando o diff toca os caminhos listados em `.prumo/criticos`.

  Tudo em Python só com a biblioteca padrão, sem binário nem serviço. Não é um rtk: é uma porta em três pontos.

## Invariantes do próprio Prumo

1. Toda tarefa despachada declara o nível e o tipo.
2. Nenhum código de nível 3 começa sem a ficha revisada.
3. Toda correção cita rodada, classe e invariante; com as travas, a correção sem esses campos é recusada.
4. A 2ª rodada da mesma classe não gera um 3º despacho de correção sem uma "decisão de desenho" registrada.
5. Revisão sem contrato não bloqueia.
6. Todo fechamento registra lição e mecanismo, ou "nenhum".
7. O nível 1 continua barato: nenhuma trava dispara nele.

## Fora do escopo (v0.1)

- Reescrever planos, TDD ou revisão do superpowers.
- Painel ou serviço.
- Métrica automática. Os números saem dos registros de rodada e do git, numa revisão manual a cada 2 semanas.
- Abrir o repositório ao público antes de 2 semanas de uso com números.

## Regra de parada da v0.1

Pronto quando:
- a skill e o cartão estão instalados no PC (Claude e Codex);
- os três hooks têm testes que recusam os casos de origem e deixam passar o nível 1;
- a skill de revisão de plano não manda mais redespachar quando não há objeção;
- as notas de memória viraram ponteiros;
- um ensaio sobre o histórico de 04/12 mostra o disjuntor parando na 2ª rodada.

Mac, VPS (CTO) e os repositórios de produto ficam para a v0.2.

## Riscos

- **Virar burocracia:** mitigado pelo nível 1 sem trava e pela poda a cada 2 semanas.
- **Hook bloquear despacho legítimo:** mitigado por recusa com a mensagem do campo que falta e por uma saída explícita, `tipo: livre` com motivo, que fica registrada.
- **Texto que ninguém lê:** mitigado porque o cartão é curto e os moldes vão dentro do pedido, que é o único texto que o subagente lê.
