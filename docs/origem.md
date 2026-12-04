# O caso de 04/12/2026

Uma equipe precisava garantir que repetir um pedido de desfazer uma publicação não cobrasse a cota nem executasse a volta duas vezes. Também precisava retomar com segurança uma limpeza interrompida entre a remoção de uma tag e a de uma pasta.

Nas frentes L e M, as correções aproximaram a reserva da tag da limpeza e passaram a conferir a identidade da publicação. Nas revisões seguintes, cada janela de queda entre duas gravações produziu outra variante da mesma dúvida: como saber se este pedido já foi atendido?

Entre N e P, novos testes mostraram que era possível gastar a cota sem guardar o pedido, guardar o pedido sem contar o uso ou receber de novo um pedido já consumido. A ordem das gravações mudava. O protocolo continuava sem identificador do pedido.

Na frente Q, a cobrança passou a usar um diário com chave estável. A equipe explicitou também quem podia escrever as tags, quais estados antigos de fato existiam e qual desvio de cota podia aceitar. Repetir uma volta sem pedido novo continuou inaceitável. A frente R tratou o efeito operacional restante.

A ficha de desenho estima sete rodadas, com cerca de 60% do custo em retrabalho. Uma revisão fresca de desenho identificou o problema que levaria a outra rodada. Daí a regra do Prumo: quando a classe se repete, leia o histórico e decida sobre o desenho antes de mandar corrigir de novo.
