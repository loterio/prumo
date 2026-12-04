"""Instala os dois níveis do Prumo e preserva configurações locais."""
import argparse
from datetime import datetime
import json
import os
from pathlib import Path
import shlex
import shutil
import stat
import sys
import tempfile


ORIGEM = Path(__file__).resolve().parent
INICIO = "<!-- prumo:inicio -->"
FIM = "<!-- prumo:fim -->"
FERRAMENTAS = "Agent|mcp__t3-code__delegate_task"


def gravar(destino, conteudo):
    existe = destino.exists()
    if existe and destino.read_bytes() == conteudo:
        return
    destino.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=destino.parent, delete=False) as arquivo:
        temporario = Path(arquivo.name)
    try:
        temporario.write_bytes(conteudo)
        if existe:
            data = datetime.now().strftime("%Y%m%d-%H%M%S-%f")
            copia = destino.with_name(f"{destino.name}.{data}.bak")
            with copia.open("xb") as saida:
                os.chmod(copia, stat.S_IMODE(destino.stat().st_mode))
                with destino.open("rb") as entrada:
                    shutil.copyfileobj(entrada, saida)
            shutil.copymode(destino, temporario)
        os.replace(temporario, destino)
    finally:
        temporario.unlink(missing_ok=True)


def com_cartao(destino):
    texto = destino.read_bytes().decode("utf-8") if destino.exists() else ""
    quebra = "\r\n" if "\r\n" in texto else "\n"
    cartao = (ORIGEM / "cartao.md").read_text(encoding="utf-8").strip().replace("\n", quebra)
    if INICIO in texto or FIM in texto:
        if texto.count(INICIO) != 1 or texto.count(FIM) != 1 or texto.index(INICIO) > texto.index(FIM):
            raise ValueError(f"Marcadores do cartão inconsistentes em {destino}.")
        texto = texto[:texto.index(INICIO)] + cartao + texto[texto.index(FIM) + len(FIM):]
    else:
        separador = "" if not texto or texto.endswith("\n") else quebra
        texto += separador + cartao + quebra
    return texto.encode("utf-8")


def com_hook(destino, roteiro):
    dados = json.loads(destino.read_bytes()) if destino.exists() else {}
    interpretador = Path(sys.executable).as_posix()
    comando = f"{shlex.quote(interpretador)} -X utf8 {shlex.quote(roteiro.as_posix())}"
    grupos = dados.setdefault("hooks", {}).setdefault("PreToolUse", [])
    if not isinstance(grupos, list):
        raise ValueError("PreToolUse precisa ser uma lista.")
    for grupo in grupos:
        if grupo.get("matcher") == FERRAMENTAS:
            acoes = grupo["hooks"]
            if not isinstance(acoes, list):
                raise ValueError("O grupo do Prumo precisa de uma lista de hooks.")
            for acao in acoes:
                if acao.get("type") != "command":
                    continue
                anterior = acao.get("command", "")
                if anterior == comando:
                    return destino.read_bytes()
                try:
                    partes = shlex.split(anterior)
                except ValueError:
                    continue
                if partes[1:] == ["-X", "utf8", roteiro.as_posix()]:
                    acao["command"] = comando
                    break
            else:
                acoes.append({"type": "command", "command": comando})
            break
    else:
        grupos.append({"matcher": FERRAMENTAS, "hooks": [{"type": "command", "command": comando}]})
    return (json.dumps(dados, indent=2, ensure_ascii=False) + "\n").encode("utf-8")


def instalar(nivel, alvo):
    alteracoes = {}
    for agente, instrucoes in ((".claude", "CLAUDE.md"), (".codex", "AGENTS.md")):
        destino = alvo / agente
        for arquivo in sorted((ORIGEM / "skill").rglob("*.md")):
            relativo = arquivo.relative_to(ORIGEM / "skill")
            alteracoes[destino / "skills/prumo" / relativo] = arquivo.read_bytes()
        alteracoes[destino / instrucoes] = com_cartao(destino / instrucoes)
    if nivel == "travas":
        travas = alvo / ".prumo/travas"
        for arquivo in sorted((ORIGEM / "travas").glob("*.py")):
            alteracoes[travas / arquivo.name] = arquivo.read_bytes()
        ajustes = alvo / ".claude/settings.json"
        alteracoes[ajustes] = com_hook(ajustes, travas / "prumo_despacho.py")
    for destino, conteudo in alteracoes.items():
        gravar(destino, conteudo)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("nivel", choices=("leve", "travas"))
    cli.add_argument("--alvo", type=Path, default=Path.home())
    args = cli.parse_args()
    try:
        instalar(args.nivel, args.alvo.resolve())
    except (ValueError, OSError, AttributeError, TypeError, KeyError) as erro:
        # Erros de configuração podem conter valores privados.
        sys.exit(f"Falha na instalação ({type(erro).__name__}). Confira arquivos, marcadores e permissões.")
    print(f"Instalação {args.nivel} conferida.")
