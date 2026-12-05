<p align="center">
  <img src="docs/divulgacao/imagens/capa.png" alt="Prumo: muito movimento, pouca execução. Uma skill para agentes de IA enquadrarem o risco, combinarem o que precisa ser verdade e pararem de corrigir em círculo." width="100%">
</p>

# Prumo: skill para agentes de IA pararem de corrigir em círculo

**Da [Solos](https://soloscompany.com.br), criada por [Fabio Lotério](https://www.linkedin.com/in/fabio-vitor-loterio-651733188). Faz agentes de IA pensarem o mínimo necessário no momento certo, para não refazerem o trabalho.**

Página do projeto: **[soloscompany.com.br/projetos/prumo](https://soloscompany.com.br/projetos/prumo)**

O Prumo enquadra cada tarefa pelo risco, combina antes do código o que precisa ser verdade e decide quando parar de corrigir. Também serve para decisões com dúvida ou controvérsia, mesmo quando o agente não constrói nada. Funciona sozinho no Claude Code, no Codex e no Hermes, e aproveita o [superpowers](https://github.com/obra/superpowers) quando ele está instalado.

> "Estar no prumo": na vertical certa, sem pender para um lado.

---

## Por que existe

Em 4 de dezembro de 2026, uma equipe de agentes passou **sete rodadas** corrigindo variantes do mesmo problema. Cada revisão achava mais um furo, cada correção fechava aquele furo, e a revisão seguinte achava outro da mesma família. O relato completo, sem dado de cliente, está em [docs/origem.md](docs/origem.md).

| | |
|---|---|
| **7** rodadas | no mesmo ponto, com a mesma classe de problema |
| **~60%** do custo | foi retrabalho, pela estimativa da ficha |
| **6ª** rodada | só então as regras que o código precisava garantir foram escritas |
| **minutos** | foi o que um revisor fresco levou para achar o furo que viraria a 8ª rodada |

Faltou pensar na hora certa, não conhecimento técnico. Os furos vazavam por quatro motivos:

1. **Os pedidos premiavam movimento.** "Corrija estes N achados" gera o menor remendo local. "Ache mais" sempre acha mais, ainda mais em código com concorrência.
2. **Ninguém tinha a pergunta "por que isso continua aparecendo?".** Cada rodada era tratada como se fosse a primeira.
3. **O freio contava errado.** O limite de rodadas contava por tarefa, e cada frente nova (L, M, N…) zerava o contador.
4. **Lição virava nota, e nota não trava nada.** Subagentes não leem a memória de quem orquestra. Para eles só existe o texto do pedido.

A resposta foi uma skill de método, moldes fixos de pedido e travas mecânicas onde dá. No mesmo dia, o disjuntor armou num trabalho real. Em vez de mais um remendo, saiu um redesenho que **tirou 183 linhas** de produção.

## Como funciona

```mermaid
flowchart LR
    A[Enquadrar<br/>nível 1, 2 ou 3] --> B{Nível 3?}
    B -- sim --> C[Contratar<br/>ficha + revisão<br/>fresca do desenho]
    B -- não --> D
    C --> D[Executar<br/>moldes de pedido]
    D --> E[Revisar<br/>com contrato]
    E -- nada bloqueia --> G[Fechar<br/>lição e mecanismo]
    E -- achado --> F{Classe já<br/>apareceu?}
    F -- não --> D
    F -- sim --> H[Disjuntor<br/>olhar fresco lê o histórico]
    H -- redesenhar --> C
    H -- aceitar pela<br/>regra de parada --> G
```

1. **Enquadrar.** Toda tarefa recebe um nível, com o motivo em uma linha.
2. **Contratar (só no nível 3).** Uma ficha de uma página: 3 a 7 invariantes, a identidade de toda operação repetível, o modelo de ameaça e a regra de parada. Um revisor com contexto independente lê o desenho uma vez, de preferência outro modelo.
3. **Executar.** Os pedidos a subagentes seguem [moldes](skill/referencias/moldes.md) que já levam o contrato dentro, porque o pedido é o único texto que o subagente lê.
4. **Revisar com contrato.** Um achado só bloqueia se trouxer a regra violada, um cenário dentro do modelo, o efeito real e a classe. **"Nada bloqueia" é um resultado válido.**
5. **Disjuntor.** Se a mesma classe de problema aparece em duas rodadas distintas, as correções param. Um olhar fresco lê o histórico, não o diff, e decide entre redesenhar e aceitar pela regra de parada.
6. **Fechar.** O handoff responde a três perguntas: o nível estava certo? Houve lição repetida? Que mecanismo nasceu dela (teste, trava, checagem) ou "nenhum"?

### Rigor do tamanho do risco

| Nível | Quando | O que exige |
|---|---|---|
| **1** | Desfaz com um comando, sem estado gravado e sem efeito no ar | Fazer, conferir rodando, commit |
| **2** | Comportamento novo, reversível por revert | Plano de 5 linhas, testes, uma revisão e no máximo uma rodada de correção |
| **3** | Um "sim" em qualquer das [cinco perguntas](skill/referencias/niveis.md): estado entre processos ou que sobrevive a queda, ação irreversível, efeito no ar sem humano, envio a terceiros, credencial | Ficha, revisão fresca do desenho, testes das invariantes, uma revisão de código, até uma rodada de correção e prova ponta a ponta antes de ligar |

Na dúvida entre 1 e 2, é 1. O desenho tem teto de cerca de 15% do esforço estimado. A burocracia só aparece onde o erro é caro.

### Modo decisão

Serve para agentes que diagnosticam, recomendam ou operam. Diante de dúvida, o agente separa fato conferido de suposição, diz se a ação se desfaz e quem decide, e dá o menor passo reversível que distingue as hipóteses. Veja [decisao.md](skill/referencias/decisao.md).

## Dois níveis de instalação

Uma analogia ajuda: a **skill é o checklist do piloto**, e as **travas são o disjuntor do quadro de luz**.

- **Leve: só texto, qualquer agente.** Instala a skill e um [cartão de 8 linhas](cartao.md) nas instruções pessoais. O agente segue o método porque leu. Funciona no Claude Code, no Codex e no Hermes.
- **Travas: inclui o leve, para o Claude Code.** Dois scripts em Python, só com a biblioteca padrão, sem binário nem serviço:
  - **`prumo_rodadas`** registra trabalhos, rodadas, classes de achado e decisões de desenho em `~/.prumo/trabalhos/<id>.json`.
  - **`prumo_despacho`** é um hook `PreToolUse` em `Agent` e na delegação do T3. Ele confere o cabeçalho de cada pedido a subagente, registra a rodada a partir do próprio pedido de correção e **recusa** a correção quando a classe se repete sem uma decisão de desenho registrada.

Quando o disjuntor arma, o despacho volta com esta mensagem:

```text
tipo: corrigir
nivel: 2
trabalho: ensaio
rodada: M
classe: apagar-tag
invariante: Cada pedido produz um efeito.
```

```text
Prumo: O disjuntor impede esta correção: apagar-tag. Reveja o histórico e registre a decisão de desenho.
```

Os testes refazem o histórico de 04/12. A segunda rodada com a mesma classe é recusada, a decisão de desenho registrada libera o despacho e uma tarefa de nível 1 passa sem cabeçalho.

## Instalação

Na raiz do repositório, com Python 3.9 ou superior:

| Nível | Windows, PowerShell | macOS ou Linux |
|---|---|---|
| Leve | `.\instalar.ps1 leve` | `sh instalar.sh leve` |
| Travas, inclui o leve | `.\instalar.ps1 travas` | `sh instalar.sh travas` |

O nível leve copia a skill para Claude e Codex e atualiza o cartão nos arquivos pessoais de instruções. No Hermes, cole o conteúdo de [cartao.md](cartao.md) nas instruções e disponibilize a [skill](skill/SKILL.md) com as referências.

Com as travas, o primeiro despacho abre um trabalho de nível 2. No nível 3, use `abrir --ficha` e registre a revisão antes de implementar ou corrigir. Os comandos estão em [disjuntor.md](skill/referencias/disjuntor.md).

Os instaladores preservam as outras configurações e fazem uma cópia datada de cada arquivo que precisam mudar. Para ensaiar sem tocar no seu perfil, acrescente `--alvo <pasta-temporária>` a qualquer comando.

Para conferir as travas:

```sh
python3 -m unittest discover -s travas -v
```

## O que tem aqui

```text
skill/SKILL.md              o ciclo em seis passos
skill/referencias/          níveis, ficha, moldes, revisão, disjuntor, fechamento, decisão, modelos
cartao.md                   as 8 linhas que todo agente carrega sempre
travas/                     prumo_rodadas.py, prumo_despacho.py e os testes
instalar.{py,sh,ps1}        instaladores leve e travas
docs/desenho.md             a ficha de desenho da v0.1, com as invariantes do próprio Prumo
docs/origem.md              o caso de 04/12/2026
docs/divulgacao/            capa, carrossel, textos dos posts e o gerador das peças
```

## Feito pela Solos

A [Solos](https://soloscompany.com.br) é a empresa de tecnologia de Fabio Lotério, em Brusque, Santa Catarina. Fazemos sites, lojas virtuais e [automação com IA e agentes de IA para empresas](https://soloscompany.com.br/servicos/desenvolvimento-ia), como a [secretária de IA no WhatsApp](https://soloscompany.com.br/servicos/secretaria-ia-whatsapp). O Prumo é o método que os nossos próprios agentes seguem para entregar com menos retrabalho.

Quer agentes de IA assim na sua empresa? [Fale com a Solos pelo WhatsApp](https://wa.me/5547984698924?text=Ol%C3%A1!%20Vi%20o%20Prumo%20no%20GitHub%20e%20quero%20conversar%20sobre%20agentes%20de%20IA.).

## Estado atual

- **v0.1** implementada para uso privado. Está instalada em uma máquina, com Claude Code e Codex, nos dois níveis.
- **Medição:** a avaliação de rodadas, custo e retrabalho será manual, depois de duas semanas de uso, a partir dos registros em `~/.prumo/trabalhos`. As regras que nunca dispararem serão cortadas.
- **v0.2:** adoção em mais máquinas e servidores, checagem de caminho crítico no CI (`prumo-critico`) e integração com repositórios de produto.
