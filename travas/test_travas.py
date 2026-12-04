import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor


PASTA = Path(__file__).resolve().parent


class Ensaio(unittest.TestCase):
    def setUp(self):
        pasta = tempfile.TemporaryDirectory()
        self.addCleanup(pasta.cleanup)
        self.raiz = Path(pasta.name)
        self.ambiente = dict(os.environ, PRUMO_HOME=pasta.name, PYTHONUTF8="1")

    def executar(self, nome, *args, entrada=None):
        return subprocess.run([sys.executable, str(PASTA / nome), *args],
                              input=entrada, capture_output=True, encoding="utf-8",
                              env=self.ambiente, timeout=20)

    def cli(self, *args):
        resultado = self.executar("prumo_rodadas.py", *args)
        self.assertEqual(resultado.returncode, 0, resultado.stderr)
        return resultado.stdout

    def despacho(self, texto, codigo=0, mensagem="", ferramenta="Agent", **campos):
        chave = "prompt" if ferramenta == "Agent" else "task"
        entrada = {"tool_name": ferramenta, "tool_input": {chave: texto, **campos}}
        resultado = self.executar("prumo_despacho.py", entrada=json.dumps(entrada))
        self.assertEqual(resultado.returncode, codigo, resultado.stderr)
        if codigo == 2:
            self.assertIn(mensagem, resultado.stderr.splitlines()[0])
            self.assertIn("tipo:", resultado.stderr)
        else:
            self.assertEqual(resultado.stderr, "")

    def corrigir(self, nome, classe="apagar-tag"):
        return (f"tipo: corrigir\nnivel: 2\ntrabalho: ensaio\nrodada: {nome}\n"
                f"classe: {classe}\ninvariante: Cada pedido produz um efeito.")

    def test_historico_de_quatro_de_dezembro(self):
        self.cli("abrir", "ensaio", "--nivel", "2")
        for nome in ("L", "M"):
            self.despacho(self.corrigir(nome))
            self.cli("rodada", "ensaio", "--rodada", nome, "--classe", "apagar-tag")
        self.despacho(self.corrigir("N", "outra"), 2, "disjuntor")
        self.cli("decisao", "ensaio", "--texto", "Rever a identidade antes da retomada.")
        self.despacho(self.corrigir("N"))
        for nome in ("N", "O", "P"):
            self.cli("rodada", "ensaio", "--rodada", nome, "--classe", "apagar-tag",
                     "--classe", "cota-desfaz")
        self.assertIn("armado", self.cli("status", "ensaio"))
        self.despacho(self.corrigir("Q"), 2, "disjuntor")
        self.cli("decisao", "ensaio", "--texto", "Registrar cada pedido com chave estável.")
        self.despacho(self.corrigir("Q"))
        for nome in ("Q", "R"):
            self.cli("rodada", "ensaio", "--rodada", nome, "--classe", "cota-desfaz")
        self.despacho(self.corrigir("S"), 2, "disjuntor")
        self.cli("decisao", "ensaio", "--texto", "Aceitar o desvio previsto no contrato.")
        self.despacho(self.corrigir("S"), ferramenta="mcp__t3-code__delegate_task")

    def test_mesma_rodada_e_ordem_do_registro(self):
        self.cli("abrir", "ensaio", "--nivel", "2")
        for nome in ("A", "A"):
            self.cli("rodada", "ensaio", "--rodada", nome, "--classe", "Cota")
        self.assertIn("desarmado", self.cli("status", "ensaio"))
        self.cli("decisao", "ensaio", "--texto", "Revisão anterior.")
        self.cli("rodada", "ensaio", "--rodada", "B", "--classe", "cota")
        # A segunda ocorrência arma mesmo com uma decisão entre A e B.
        self.despacho(self.corrigir("C"), 2, "disjuntor")

    def test_nivel_um(self):
        self.despacho("tipo: implementar\nnivel: 1\n\nAjuste o espaçamento.")
        self.assertEqual(list(self.raiz.iterdir()), [])

    def test_campos(self):
        campos = self.corrigir("M").splitlines()
        for linha in campos:
            with self.subTest(linha=linha):
                restante = "\n".join(c for c in campos if c != linha)
                self.despacho(restante, 2, linha.split(":")[0])
        for texto, campo in [("tipo: outro\nnivel: 1", "tipo"),
                             ("tipo: pesquisa\nnivel: 4", "nivel"),
                             ("tipo: livre\nnivel: 1", "motivo")]:
            self.despacho(texto, 2, campo)

    def test_livre(self):
        cab = "tipo: livre\nnivel: 1\nmotivo: pedido excepcional\n\n"
        self.despacho(cab + "Corrija estes três achados.", 2, "rodada")
        self.despacho(cab + "Compare as opções.")

    def test_livre_consulta_registro(self):
        self.cli("abrir", "ensaio", "--nivel", "2")
        cab = self.corrigir("P").replace("tipo: corrigir", "tipo: livre\nmotivo: exceção")
        self.despacho(cab + "\n\nCorrija os achados.")
        eventos = json.loads((self.raiz / "trabalhos/ensaio.json").read_bytes())["eventos"]
        self.assertEqual(eventos[-1]["cabecalho"]["motivo"], "exceção")
        for rodada in ("L", "M"):
            self.cli("rodada", "ensaio", "--rodada", rodada, "--classe", "cota-desfaz")
        self.despacho(cab + "\n\nCorrija os achados.", 2, "disjuntor")
        self.despacho(cab + "\n\nAplique as correções da revisão.", 2, "disjuntor")

    def test_leitura(self):
        for tipo in ("Explore", "Plan", "web-fetch", "claude-code-guide"):
            self.despacho("Leia o histórico.", subagent_type=tipo)
        self.despacho("")

    def test_erro_interno(self):
        resultado = self.executar("prumo_despacho.py", entrada="{")
        self.assertEqual(resultado.returncode, 0)
        self.assertIn("aviso", resultado.stderr.lower())

    def test_registro_ilegivel_libera_com_aviso(self):
        self.cli("abrir", "ensaio", "--nivel", "2")
        arquivo = self.raiz / "trabalhos/ensaio.json"
        arquivo.write_bytes(b"{")
        entrada = {"tool_name": "Agent", "tool_input": {"prompt": self.corrigir("M")}}
        resultado = self.executar("prumo_despacho.py", entrada=json.dumps(entrada))
        self.assertEqual(resultado.returncode, 0)
        self.assertIn("aviso", resultado.stderr)
        self.assertEqual(arquivo.read_bytes(), b"{")

    def test_contrato_antes_de_executar(self):
        cab = "tipo: implementar\nnivel: 3\ntrabalho: alto"
        self.despacho(cab, 2, "abrir")
        self.cli("abrir", "alto", "--nivel", "3")
        self.despacho(cab, 2, "ficha")
        ficha = self.raiz / "ficha.md"
        ficha.write_text("Contrato aprovado.", encoding="utf-8")
        self.cli("abrir", "alto", "--nivel", "3", "--ficha", str(ficha))
        self.despacho(cab, 2, "decisao")
        self.cli("decisao", "alto", "--texto", "Revisão fresca concluída. Executar.")
        self.despacho(cab)

    def test_gravacoes_concorrentes(self):
        self.cli("abrir", "ensaio", "--nivel", "2")
        with ThreadPoolExecutor(4) as grupo:
            list(grupo.map(lambda n: self.cli("rodada", "ensaio", "--classe", str(n)), range(8)))
        eventos = json.loads((self.raiz / "trabalhos/ensaio.json").read_text("utf-8"))["eventos"]
        self.assertEqual(sum(e["tipo"] == "rodada" for e in eventos), 8)
        self.assertIn("ensaio", self.cli("listar"))
