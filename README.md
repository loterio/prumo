# Prumo

Prumo é uma skill para enquadrar tarefas de agentes, combinar o que precisa ser verdadeiro e decidir quando parar de corrigir. Serve também para decisões com dúvida ou controvérsia. Funciona sozinha e aproveita o superpowers quando disponível.

Em 04/12, uma equipe passou sete rodadas corrigindo variantes de um problema de identidade. O Prumo transforma a repetição em um pedido de revisão do desenho. Leia o [relato de origem](docs/origem.md) e a [ficha da v0.1](docs/desenho.md).

## Instalação

Na raiz do repositório, com Python 3.9 ou superior, escolha um nível.

| Nível | Windows, PowerShell | macOS ou Linux |
|---|---|---|
| Leve | `.\instalar.ps1 leve` | `sh instalar.sh leve` |
| Travas, inclui o leve | `.\instalar.ps1 travas` | `sh instalar.sh travas` |

O nível leve copia a skill para Claude e Codex e atualiza o cartão nos arquivos pessoais de instruções. No Hermes, cole o conteúdo de [cartao.md](cartao.md) nas instruções e disponibilize a [skill](skill/SKILL.md) com suas referências.

Com as travas, o primeiro despacho abre o trabalho de nível 2. No nível 3, use `abrir --ficha` e registre a revisão antes de implementar ou corrigir. O hook PreToolUse do Claude Code para Agent e delegação pelo T3 registra a rodada pelo cabeçalho de cada correção aceita. Consulte os [exemplos da CLI](skill/referencias/disjuntor.md).

Os instaladores preservam as demais configurações e criam cópia datada de cada arquivo existente que precisa mudar. Para ensaiar, acrescente `--alvo <pasta-temporária>` a qualquer comando.

## Estado atual

v0.1 implementada para adoção privada. Execute `python -m unittest discover -s travas -v` para conferir as travas e o ensaio de 04/12. A instalação no perfil real é uma etapa do orquestrador. A avaliação de custo e retrabalho será manual após duas semanas de uso. A adoção em Mac e VPS, a checagem de caminho crítico no CI e a integração com repositórios de produto ficam para a v0.2.
