"""Registro local de rodadas, decisões e despachos do Prumo."""
import argparse
from contextlib import closing, contextmanager
import json
import os
from pathlib import Path
import re
import sqlite3
import sys
import tempfile
import unicodedata


class Recusa(Exception):
    """O pedido precisa de ajuste antes de prosseguir."""


def pasta():
    return Path(os.environ.get("PRUMO_HOME", Path.home() / ".prumo")) / "trabalhos"


def caminho(trabalho):
    if (not re.fullmatch(r"[a-z0-9][a-z0-9_-]{0,95}", trabalho)
            or re.fullmatch(r"con|prn|aux|nul|(?:com|lpt)[0-9]", trabalho)):
        raise Recusa("trabalho: use um identificador com letras minúsculas, números, hífen ou sublinhado.")
    return pasta() / (trabalho + ".json")


def ler(arquivo):
    if not arquivo.exists():
        raise Recusa("É preciso abrir o trabalho com o comando abrir.")
    return json.loads(arquivo.read_text(encoding="utf-8"))


@contextmanager
def editar(trabalho, criar=False):
    arquivo = caminho(trabalho)
    arquivo.parent.mkdir(parents=True, exist_ok=True)
    # O sistema libera a transação mesmo se o processo cair durante a escrita.
    with closing(sqlite3.connect(arquivo.parent / ".escrita.sqlite", timeout=15)) as trava:
        trava.execute("BEGIN IMMEDIATE")
        dados = {} if criar and not arquivo.exists() else ler(arquivo)
        yield dados
        with tempfile.NamedTemporaryFile(dir=arquivo.parent, delete=False) as saida:
            temporario = Path(saida.name)
        try:
            with temporario.open("w", encoding="utf-8") as saida:
                json.dump(dados, saida, ensure_ascii=False, indent=2)
                saida.write("\n")
                saida.flush()
                os.fsync(saida.fileno())
            os.replace(temporario, arquivo)
        finally:
            temporario.unlink(missing_ok=True)


def chave(texto):
    return unicodedata.normalize("NFC", texto.strip().casefold())


def evento_rodada(nome, classes, eventos):
    classes = sorted({chave(c) for c in classes})
    if "" in classes:
        raise Recusa("Informe uma classe não vazia.")
    if nome is None:
        nome = f"#{len(eventos) + 1}"
    else:
        nome = nome.strip()
        if not nome or nome.startswith("#"):
            raise Recusa("Informe uma rodada não vazia, sem o prefixo #.")
    return {"tipo": "rodada", "rodada": nome, "classes": classes}


def bloqueios(eventos):
    vistas = set()
    classes = set()
    desde_decisao = set()
    armadas = set()
    for evento in eventos:
        if evento["tipo"] == "decisao":
            armadas.clear()
            desde_decisao.clear()
        elif evento["tipo"] == "rodada":
            # A decisão autoriza a retomada pelo hook. Um achado novo da
            # revisão manual continua contando contra todo o histórico.
            anteriores = desde_decisao if evento.get("origem") == "despacho" else classes
            for classe in evento["classes"]:
                par = (classe, evento["rodada"])
                if par not in vistas:
                    if classe in anteriores:
                        armadas.add(classe)
                    vistas.add(par)
                    classes.add(classe)
                desde_decisao.add(classe)
    return sorted(armadas)


def rodada_final(eventos):
    autorizada = False
    for evento in eventos:
        if evento["tipo"] == "decisao" and re.search(
            r"\brodada\s+final\b", evento.get("texto", ""), re.I
        ):
            autorizada = True
        elif autorizada and evento["tipo"] == "rodada" and evento.get("origem") == "despacho":
            return evento["rodada"]
    return None


def atualizar(args):
    with editar(args.id, criar=args.comando == "abrir") as dados:
        if args.comando == "abrir":
            if dados and dados["nivel"] != args.nivel:
                raise Recusa("O nível difere do trabalho já aberto.")
            dados.update(nivel=args.nivel)
            eventos = dados.setdefault("eventos", [])
            if args.ficha:
                ficha = args.ficha.resolve()
                if not ficha.is_file():
                    raise Recusa("A ficha precisa existir.")
                if str(ficha) != dados.get("ficha"):
                    dados["ficha"] = str(ficha)
                    eventos.append({"tipo": "ficha", "caminho": str(ficha)})
        elif args.comando == "decisao":
            if not args.texto.strip():
                raise Recusa("Informe o texto da decisão.")
            dados["eventos"].append({"tipo": "decisao", "texto": args.texto.strip()})
        else:
            eventos = dados["eventos"]
            evento = evento_rodada(args.rodada, args.classe, eventos)
            evento["achado"] = args.achado
            eventos.append(evento)
            print(f"Rodada {evento['rodada']}.")


def principal():
    cli = argparse.ArgumentParser(description=__doc__)
    comandos = cli.add_subparsers(dest="comando", required=True)
    abrir = comandos.add_parser("abrir")
    abrir.add_argument("id")
    abrir.add_argument("--nivel", required=True, type=int, choices=(1, 2, 3))
    abrir.add_argument("--ficha", type=Path)
    rodada = comandos.add_parser("rodada")
    rodada.add_argument("id")
    rodada.add_argument("--classe", required=True, action="append")
    rodada.add_argument("--rodada")
    rodada.add_argument("--achado", default="")
    decisao = comandos.add_parser("decisao")
    decisao.add_argument("id")
    decisao.add_argument("--texto", required=True)
    comandos.add_parser("status").add_argument("id")
    comandos.add_parser("listar")
    args = cli.parse_args()
    if args.comando == "listar":
        for arquivo in sorted(pasta().glob("*.json")):
            print(arquivo.stem)
    elif args.comando == "status":
        classes = bloqueios(ler(caminho(args.id))["eventos"])
        print("Disjuntor armado: " + ", ".join(classes) if classes else "Disjuntor desarmado.")
    else:
        atualizar(args)


if __name__ == "__main__":
    try:
        principal()
    except (Recusa, OSError, ValueError, sqlite3.Error) as erro:
        sys.exit(f"Falha no registro: {erro}")
