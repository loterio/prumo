# Enquadramento

Uma resposta afirmativa a qualquer pergunta leva ao nível 3.

1. A operação grava estado escrito por mais de um processo ou que precisa sobreviver a uma queda?
2. A ação é irreversível, como apagar, publicar, migrar dados, movimentar dinheiro ou emitir nota fiscal?
3. Produz efeito no ar sem intervenção humana?
4. Envia algo ativamente a terceiros, como mensagem, e-mail ou pedido? Uma página que o cliente só vê fica fora deste critério.
5. Mexe em credencial ou permissão?

Um caminho crítico declarado no repositório também leva ao nível 3. Limite o desenho a cerca de 15% do esforço estimado.

| Nível | Escolha e evidência |
|---|---|
| 1 | Desfaz com um comando, sem estado gravado ou efeito no ar. Ajustar espaçamento em preview local: executar, conferir e fazer commit. Na dúvida entre 1 e 2, use 1. |
| 2 | Comportamento novo reversível por revert. Mudar um filtro de tema de e-commerce em homologação: plano de cinco linhas, teste, uma revisão final e até uma rodada de correção. Um roteiro novo de triagem do Solito em piloto interno também cabe aqui, com critério de avaliação e volta imediata ao anterior. |
| 3 | Uma rotina que grava progresso e retoma após queda exige ficha, uma revisão fresca do desenho, testes das invariantes, uma revisão de código e até uma rodada de correção dos achados dessa revisão. Registre os achados posteriores como pendências. Só autorize a entrada no ar com prova real ponta a ponta. |

Sem código, registre a evidência do passo que se desfaz e de como voltar.
