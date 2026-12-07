# Ficha de contrato do nível 3

Preencha em uma página antes de executar.

- **Trabalho e resultado:** identificador estável, comportamento observável, responsável pela decisão.
- **Invariantes (3 a 7):** numere cada regra que deve permanecer verdadeira. Para cada uma, cite um cenário e a prova que permitiria ligar a entrada.
- **Identidade:** para cada operação repetível, qual chave identifica o mesmo pedido? Quando nasce uma nova tentativa? O que ocorre em repetição, concorrência e retomada depois de queda?
- **Modelo de ameaça:** quem pode agir ou gravar? Que falhas entram? O que fica fora e com qual evidência?
- **Regra de parada:** quais provas bastam para aceitar? Que risco residual é aceitável e quem pode aceitá-lo?
- **Tela de referência (trabalho com interface):** para cada tela, aponte a tela já aprovada que serve de molde, com o caminho do código e uma captura. Uma tela sem molde nasce de uma decisão registrada e nunca de uma composição improvisada.
- **Revisão fresca:** registre quem leu com contexto independente, objeções verificadas, decisão e justificativa. Mantenha a entrada desligada até a prova.

Com as travas, vincule a ficha ao abrir o trabalho e registre a conclusão da revisão com `decisao --texto`.

## Peças (opcional)

Para cada peça, registre o contrato (o que entra e o que sai), o dono, os arquivos que só ela toca e o teste de solda. Despache ao mesmo tempo as peças com contrato fechado e sem arquivos em comum, cada uma em seu checkout. A solda é o teste de integração das peças reunidas.
