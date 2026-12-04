"""Validação de pedidos para o PreToolUse do Claude Code."""
import json
from pathlib import Path
import re
import sys


MOLDE = """tipo: implementar | corrigir | revisar | desenho | pesquisa | livre
nivel: 1 | 2 | 3
trabalho: <identificador nos níveis 2 e 3>
rodada: <rodada da correção>
classe: <classes da correção separadas por vírgula>
invariante: <regra violada na correção>
motivo: <justificativa de tipo livre>

<objetivo e evidência esperada>"""

LEITURA = {"Explore", "web-fetch", "claude-code-guide", "Plan"}
TIPOS = {"implementar", "corrigir", "revisar", "desenho", "pesquisa", "livre"}
CAMPOS = {"tipo", "nivel", "trabalho", "rodada", "classe", "invariante", "motivo"}


def campos_do_pedido(texto, recusa):
    campos = {}
    for linha in texto.lstrip().splitlines():
        nome, separador, valor = linha.partition(":")
        nome = nome.strip()
        if not separador or nome not in CAMPOS:
            break
        if nome in campos:
            raise recusa(f"Campo repetido: {nome}.")
        campos[nome] = valor.strip()
    return campos


def pede_correcao(texto):
    verbo = r"\b(?:corr[ie][gj]\w*|correç\w*|consert\w*|resolv\w*|resolva\w*|san[ae]\w*|arrum\w*|ajust\w*|trat[ae]\w*)\b"
    objeto = r"\b(?:achados?|apontamentos?|problemas?|defeitos?|falhas?|bugs?|itens|pendências?|revisão|revisor|findings?)\b"
    return re.search(verbo, texto, re.I) and re.search(objeto, texto, re.I)


def validar(entrada, registro):
    ferramenta = entrada.get("tool_name")
    dados = entrada.get("tool_input") or {}
    if ferramenta == "Agent":
        if dados.get("subagent_type") in LEITURA:
            return
        texto = dados.get("prompt")
    elif ferramenta in {"mcp__t3-code__delegate_task", "mcp__t3_code__delegate_task"}:
        texto = dados.get("task")
    else:
        return
    if not texto or not texto.strip():
        return

    campos = campos_do_pedido(texto, registro.Recusa)
    tipo = campos.get("tipo")
    nivel = campos.get("nivel")
    if tipo not in TIPOS:
        raise registro.Recusa("Informe um tipo válido no cabeçalho.")
    if nivel not in {"1", "2", "3"}:
        raise registro.Recusa("Informe nivel: 1, 2 ou 3.")
    correcao = tipo == "corrigir" or (tipo == "livre" and pede_correcao(texto))
    obrigatorios = []
    if nivel != "1":
        obrigatorios.append("trabalho")
    if tipo == "livre":
        obrigatorios.append("motivo")
    if correcao:
        obrigatorios.extend(("rodada", "classe", "invariante"))
    faltam = [nome for nome in obrigatorios if not campos.get(nome)]
    if faltam:
        raise registro.Recusa("Preencha no cabeçalho: " + ", ".join(faltam))
    if nivel == "1":
        return

    with registro.editar(campos["trabalho"], criar=nivel == "2") as trabalho:
        if not trabalho and nivel == "2":
            trabalho.update(nivel=int(nivel), eventos=[])
        if trabalho["nivel"] != int(nivel):
            raise registro.Recusa("O nivel precisa coincidir com o registro.")
        eventos = trabalho["eventos"]
        if nivel == "3" and tipo in {"implementar", "corrigir", "livre"}:
            if not trabalho.get("ficha") or not Path(trabalho["ficha"]).is_file():
                raise registro.Recusa("Vincule uma ficha existente com abrir --ficha.")
            ultimo = next((e for e in reversed(eventos) if e["tipo"] in {"decisao", "ficha"}), {})
            if ultimo.get("tipo") != "decisao":
                raise registro.Recusa("Registre a revisão fresca da ficha com decisao --texto.")
        if correcao:
            rodada = registro.evento_rodada(campos["rodada"], campos["classe"].split(","), eventos)
            if nivel == "3" and registro.rodada_final(eventos) not in (None, rodada["rodada"]):
                raise registro.Recusa("A rodada final de nível 3 já foi despachada. "
                                      "Registre uma pendência ou apresente a prova ponta a ponta.")
            rodada["origem"] = "despacho"
            classes = registro.bloqueios([*eventos, rodada])
            if classes:
                raise registro.Recusa("O disjuntor impede esta correção: " + ", ".join(classes)
                                      + ". Reveja o histórico e registre a decisão de desenho.")
            eventos.append(rodada)
        eventos.append({"tipo": "despacho", "cabecalho": campos})


def principal():
    try:
        import prumo_rodadas as registro
        try:
            validar(json.load(sys.stdin.buffer), registro)
        except registro.Recusa as erro:
            print(f"Prumo: {erro}\n{MOLDE}", file=sys.stderr)
            return 2
    except Exception as erro:
        print(f"Prumo: aviso de erro interno ({type(erro).__name__}). Despacho liberado.",
              file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(principal())
