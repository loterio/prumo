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
2. **Contratar (só nível 3).** Uma página com as regras que o resultado precisa garantir (3 a 7 invariantes), a identidade de toda operação repetível, o modelo de ameaça (o que está fora) e a regra de parada. Uma revisão fresca do desenho, feita por um revisor com contexto independente (de preferência outro modelo, mas não é obrigatório), e depois decide.
3. **Executar.** Com a mecânica existente. Os pedidos a subagentes usam os moldes.
4. **Revisar com contrato.** Achado só bloqueia se trouxer a invariante violada, um cenário dentro do modelo e o efeito real, e se disser se é da mesma classe de uma rodada anterior. "Nada bloqueia" é um resultado válido.
5. **Disjuntor.** Na 2ª ocorrência da mesma classe de achado, em rodadas distintas do mesmo trabalho, o trabalho para. Um olhar fresco lê o histórico, não o diff, e a saída é redesenhar ou aceitar pela regra de parada.
6. **Fechar.** O handoff responde a três perguntas: o nível estava certo? Houve lição repetida? Qual mecanismo nasceu dela (teste, trava, checagem) ou "nenhum"?

**Modo decisão**, para agentes que não constroem (CTO diagnosticando, Solito, CMO): diante de dúvida ou controvérsia, separar fato conferido de suposição, dizer se a ação se desfaz e quem decide, e agir no menor passo reversível. São as mesmas perguntas do nível 3, aplicadas a uma ação.

## Níveis

| Nível | Critério objetivo | Exige |
|---|---|---|
| 1 | Desfaz com um comando, sem estado gravado e sem efeito no ar | Fazer, conferir rodando e commit. |
| 2 | Comportamento novo, reversível por revert | Plano de 5 linhas, testes, uma revisão no fim e no máximo uma rodada de correção. |
| 3 | Um "sim" em qualquer das cinco perguntas | Ficha, uma revisão fresca, testes das invariantes, revisão com contrato, disjuntor e entrada desligada até a prova. |

As cinco perguntas do nível 3:
1. A operação grava estado escrito por mais de um processo, ou que precisa sobreviver a uma queda?
2. A ação não se desfaz (apagar, publicar, migration, dinheiro, nota fiscal)?
3. Produz efeito no ar sem intervenção humana?
4. Envia algo ativamente a terceiros (mensagem, e-mail, pedido)? Uma página que o cliente só vê não conta.
5. Mexe em credencial ou permissão?

Na dúvida entre 1 e 2, é 1. Tocou caminho crítico declarado no repo, é 3. O desenho tem teto de uns 15% do esforço estimado. No trabalho sem código, a evidência do passo que se desfaz faz o papel do commit e do revert.

Exemplos:
- **Nível 1:** ajustar espaçamento de site de cliente em preview local.
- **Nível 2:** mudar o comportamento de um filtro de tema de e-commerce em homologação, com teste e revert. Também um roteiro novo de triagem do Solito em piloto interno, com critério de avaliação e volta imediata ao anterior.
- **Nível 3:** rotina do CTO que retoma trabalhos depois de uma queda e grava o progresso.

## Produto em dois níveis de instalação

- **Leve (só texto, qualquer agente):** `SKILL.md` com as referências, mais um cartão de 8 linhas para colar no CLAUDE.md, no AGENTS.md ou nas instruções do Hermes. A instalação é copiar os arquivos ou rodar um comando.
- **Travas (opcional, Claude Code):**
  - Todo trabalho de nível 2 ou 3 tem um identificador estável (`trabalho: <id>`). Ficha, rodadas, despachos e decisões ficam ligados a ele, num registro do usuário (`~/.prumo/trabalhos/<id>.json`).
  - `prumo-rodadas`: CLI que registra rodadas e classes de achado por trabalho, e registra a "decisão de desenho" que libera o trabalho depois do disjuntor.
  - `prumo-despacho`: hook PreToolUse em `Agent` e `mcp__*delegate_task*`.
    - Exige o cabeçalho com `tipo:` (implementar, corrigir, revisar, desenho, pesquisa ou livre), `nivel:` e, nos níveis 2 e 3, `trabalho:`.
    - Em `corrigir`, exige também `rodada:`, `classe:` e `invariante:`.
    - **Consulta o registro:** se a classe já ocorreu em outra rodada do mesmo trabalho e não há decisão de desenho registrada depois disso, recusa o despacho.
    - `tipo: livre` exige um motivo e não serve de atalho para uma correção.
    - Subagentes só de leitura (Explore, busca na web) passam sem cabeçalho.

  Tudo em Python só com a biblioteca padrão, sem binário nem serviço. Não é um rtk: é uma porta em dois pontos. A checagem de caminho crítico no CI (`prumo-critico`) fica para a v0.2, junto com os repositórios de produto.

## Invariantes do próprio Prumo

1. Todo despacho, exceto os só de leitura, declara tipo e nível; níveis 2 e 3 declaram também o trabalho. O hook valida os três.
2. Nenhum código de nível 3 começa sem a ficha ligada ao trabalho, com a revisão de desenho registrada antes da execução.
3. Toda correção cita rodada, classe e invariante; com as travas, a correção sem esses campos é recusada.
4. Quando a mesma classe ocorre em duas rodadas distintas do mesmo trabalho, nenhuma nova correção é despachada sem uma decisão de desenho registrada depois disso. O hook consulta o registro.
5. Revisão sem contrato não bloqueia. No nível 2, a revisão pode bloquear por um critério explícito do plano.
6. Todo fechamento registra lição e mecanismo, ou "nenhum".
7. O nível 1 passa sem ficha nem registro de rodadas.

## Fora do escopo (v0.1)

- Reescrever planos, TDD ou revisão do superpowers.
- Painel ou serviço.
- Métrica automática. Os números saem dos registros de rodada e do git, numa revisão manual a cada 2 semanas.
- Abrir o repositório ao público antes de 2 semanas de uso com números.

## Regra de parada da v0.1

Pronto quando:
- a skill e o cartão estão instalados no PC (Claude e Codex);
- as duas travas têm testes, e o ensaio sobre o histórico de 04/12 mostra três coisas:
  - a 2ª ocorrência da mesma classe impede o 3º despacho de correção;
  - a decisão de desenho registrada libera o encaminhamento previsto;
  - um despacho legítimo de nível 1 passa;
- a skill de revisão de plano não manda mais redespachar quando não há objeção.

Fica para a adoção local: transformar as notas de memória em ponteiros para a skill. Mac, VPS (CTO), `prumo-critico` e os repositórios de produto ficam para a v0.2.

## Riscos

- **Virar burocracia:** mitigado pelo nível 1 sem trava e pela poda a cada 2 semanas.
- **Hook bloquear despacho legítimo:** mitigado por recusa com a mensagem do campo que falta e por uma saída explícita, `tipo: livre` com motivo, que fica registrada.
- **Texto que ninguém lê:** mitigado porque o cartão é curto e os moldes vão dentro do pedido, que é o único texto que o subagente lê.
