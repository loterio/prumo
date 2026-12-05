# Divulgação do Prumo

Página do projeto: **[soloscompany.com.br/projetos/prumo](https://soloscompany.com.br/projetos/prumo)**. Todas as peças levam no canto inferior direito o logo da Solos, discreto, com esse endereço.

**Títulos e SEO:** todo título fala da solução (agentes de IA sem retrabalho), da Solos e do que a Solos faz, com Fabio Lotério como autor. Na página, o título para o Google é "Prumo: skill para agentes de IA sem retrabalho | Solos".

Textos prontos para X, LinkedIn e Instagram. Todos contam a mesma história: o caso real de 04/12/2026, o porquê dos furos e o que o Prumo muda.

**Antes de postar:** o repositório `loterio/prumo` ainda é privado. A ficha prevê abrir depois de duas semanas de uso, com números. Enquanto ele estiver fechado, use as chamadas marcadas como **[repo fechado]**. Quando abrir, troque pelas marcadas **[repo aberto]**.

## Peças

| Arquivo | Tamanho | Onde usar |
|---|---|---|
| [`imagens/capa.png`](imagens/capa.png) | 1280×640 | Abertura do repositório, preview social do GitHub, imagem do 1º post no X e no LinkedIn |
| [`imagens/carrossel-1.png`](imagens/carrossel-1.png) a [`-6`](imagens/carrossel-6.png) | 1080×1350 (4:5) | Carrossel no Instagram; imagens da thread no X |
| [`imagens/carrossel.pdf`](imagens/carrossel.pdf) | 6 páginas | Carrossel no LinkedIn (publicar como documento) |

Para regerar depois de mudar um texto: `sh docs/divulgacao/fonte/gerar.sh` (Chrome + internet para as fontes). O conteúdo de cada peça está em [`fonte/pecas.html`](fonte/pecas.html).

Para usar a capa como preview social do repositório: GitHub → Settings → General → Social preview → enviar `capa.png`.

### Textos alternativos (acessibilidade)

1. Capa: "Muito movimento, pouca execução. Como sete rodadas corrigindo o mesmo problema viraram uma skill que ensina agentes de IA a parar." Um peso de prumo verde-limão em pixel pende de um fio sobre fundo azul pixelado.
2. O número 7 em pixel: "rodadas corrigindo variantes do mesmo problema". Três cartões: 60% do custo foi retrabalho; na 6ª rodada as regras foram escritas; um olhar fresco evitou a 8ª em minutos.
3. "Por que os furos vazavam": os pedidos premiavam movimento; ninguém perguntava por que o problema voltava; o freio contava por tarefa e zerava; lição virava nota, e nota não trava nada.
4. "Rigor do tamanho do risco": três níveis. 1 desfaz com um comando; 2 comportamento novo reversível; 3 estado, dinheiro, produção, terceiros ou credencial.
5. "2ª ocorrência da mesma classe de problema trava as correções", com a mensagem real do disjuntor recusando uma correção.
6. "No mesmo dia, ele nos parou": o ensaio pararia na 2ª rodada (foram sete); o redesenho tirou 183 linhas; 18 testes nas travas. "Pensar o mínimo necessário, no momento certo."

---

## X (thread)

Anexe a `capa.png` no 1º post e os slides 2, 3, 4 e 5 nos posts seguintes, um por post.

**1/7**
Em 4/12, meus agentes de IA passaram 7 rodadas corrigindo o mesmo problema.

Cada revisão achava um furo novo, cada correção fechava aquele furo, e a próxima revisão achava outro da mesma família.

~60% do custo foi retrabalho. Por isso criamos o Prumo. 🧵

**2/7**
O conhecimento técnico estava lá. O que faltou foi pensar na hora certa.

As regras que o código precisava garantir só foram escritas na 6ª rodada. E um revisor que chegou sem o contexto da equipe achou em minutos o furo que viraria a 8ª.

**3/7**
Por que vazava:

→ os pedidos premiavam movimento: "corrija estes N achados", "ache mais"
→ ninguém perguntava "por que isso continua aparecendo?"
→ o limite de rodadas contava por tarefa, e cada frente nova zerava o contador
→ lição virava nota, e nota não trava nada

**4/7**
O Prumo é uma skill para agentes de IA que dá ao rigor o tamanho do risco:

1. desfaz com um comando: faz e confere
2. reversível: plano de 5 linhas, testes, uma revisão
3. estado, dinheiro, produção ou credencial: ficha de uma página e revisão fresca do desenho antes do código

**5/7**
A peça central é um disjuntor.

Na 2ª vez que a mesma classe de problema aparece, as correções param. Um olhar fresco lê o histórico, não o código, e decide entre redesenhar e parar.

Com as travas instaladas, um hook recusa o pedido de correção. Não depende de ninguém lembrar.

**6/7**
No mesmo dia, ele parou a gente num trabalho real.

Em vez de mais um remendo, veio um redesenho que tirou 183 linhas de produção. No ensaio sobre o histórico, a esteira teria parado na 2ª rodada, e não na 7ª.

**7/7**
O resumo de tudo isso: pensar o mínimo necessário, no momento certo.

Fazer bem feito parece mais caro no começo e sai mais barato no fim, porque não tem retrabalho.

**[repo fechado]** Como funciona: soloscompany.com.br/projetos/prumo. O código abre em duas semanas, com os números.
**[repo aberto]** Página do projeto: soloscompany.com.br/projetos/prumo. Código: github.com/loterio/prumo

---

## LinkedIn

Publique o `carrossel.pdf` como documento, com o título "Prumo, da Solos: como fazer agentes de IA pararem de corrigir em círculo". O título fala da solução, da Solos e do que fazemos, que é o que aparece na busca.

> Em 4/12, meus agentes de IA passaram sete rodadas corrigindo o mesmo problema.
>
> Uma revisão achava um furo, a correção fechava esse furo, e a revisão seguinte achava outro da mesma família. Pela estimativa da própria ficha de desenho, cerca de 60% do custo daquele trabalho foi retrabalho.
>
> O mais incômodo: o conhecimento técnico estava todo lá. O que faltou foi pensar na hora certa.
>
> Olhando para trás, os furos vazavam por quatro motivos:
>
> 1. Os pedidos premiavam movimento. "Corrija estes N achados" gera o menor remendo possível, e "ache mais" sempre acha mais.
> 2. Ninguém tinha a pergunta "por que isso continua aparecendo?". Cada rodada era tratada como a primeira.
> 3. O limite de rodadas contava por tarefa, e cada frente nova zerava o contador.
> 4. As lições ficavam anotadas, mas nota não trava nada. Um subagente só lê o pedido que recebe.
>
> Daí nasceu o Prumo, uma skill de método para agentes como Claude Code, Codex e Hermes:
>
> • Rigor do tamanho do risco. Três níveis, e a burocracia só aparece onde o erro é caro.
> • No nível crítico, uma ficha de uma página com as regras que o resultado precisa garantir, lida por um revisor de contexto independente antes de qualquer código.
> • Revisão com contrato. Um achado só bloqueia com regra violada, cenário e efeito real. "Nada bloqueia" é uma resposta válida.
> • Um disjuntor. Se a mesma classe de problema aparece duas vezes, as correções param, e um olhar fresco lê o histórico e decide entre redesenhar e parar.
>
> A parte que mais me interessa é transformar lição em trava. Além do texto, o Prumo tem um hook que recusa o pedido de correção quando o disjuntor está armado. Não depende de ninguém lembrar.
>
> No mesmo dia, ele parou a gente num trabalho real. Em vez de um oitavo remendo, saiu um redesenho que tirou 183 linhas de produção.
>
> Fazer bem feito parece mais caro no começo e sai mais barato no fim.
>
> Escrevi como ele funciona na página do projeto, no site da Solos: soloscompany.com.br/projetos/prumo
>
> **[repo fechado]** Vou usar por duas semanas, medir e publicar os números junto com o código.
> **[repo aberto]** O código está aberto: github.com/loterio/prumo
>
> #IA #AgentesDeIA #EngenhariaDeSoftware #ClaudeCode #Produtividade

---

## Instagram

Carrossel com os slides 1 a 6, nessa ordem.

**Legenda:**

> Muito movimento, pouca execução. 🧭
>
> Em 4/12, meus agentes de IA passaram 7 rodadas corrigindo o mesmo problema. Cerca de 60% do custo foi retrabalho, e conhecimento técnico não faltou. O que faltou foi pensar na hora certa.
>
> Então criamos o Prumo, uma skill que ensina os agentes a:
> ▪️ dar ao rigor o tamanho do risco
> ▪️ combinar antes o que precisa ser verdade
> ▪️ parar de corrigir quando o mesmo problema volta e repensar o desenho
>
> No mesmo dia, ele parou a gente num trabalho real. O redesenho tirou 183 linhas em vez de somar mais um remendo.
>
> Fazer bem feito parece mais caro no começo e sai mais barato no fim.
>
> Arrasta para o lado para ver como funciona. O caso completo está no site da Solos: soloscompany.com.br/projetos/prumo (link na bio).
>
> #inteligenciaartificial #agentesdeia #programacao #produtividade #claudecode #tecnologia

**Stories (opcional):** slide 2 com a enquete "Seus agentes já corrigiram o mesmo bug mais de uma vez?" e o slide 6 com link para o post.
