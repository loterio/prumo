import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest


PROJETO = Path(__file__).resolve().parents[1]


class Instaladores(unittest.TestCase):
    def ensaiar(self, comando):
        with tempfile.TemporaryDirectory(prefix="prumo ensaio ") as pasta:
            alvo = Path(pasta)
            ajustes = alvo / ".claude/settings.json"
            ajustes.parent.mkdir()
            anterior = {"env": {"amostra": "valor-ficticio-privado"},
                        "hooks": {"PreToolUse": [{"matcher": "Bash", "hooks": []}]}}
            ajustes.write_text(json.dumps(anterior), encoding="utf-8")
            instrucoes = alvo / ".claude/CLAUDE.md"
            original = b"Antes\r\n<!-- prumo:inicio -->\r\nVelho\r\n<!-- prumo:fim -->\r\nDepois\r\n"
            instrucoes.write_bytes(original)

            def instalar(nivel):
                resultado = subprocess.run([*comando, nivel, "--alvo", pasta], cwd=PROJETO,
                                           capture_output=True, timeout=30)
                self.assertNotIn(b"valor-ficticio-privado", resultado.stdout + resultado.stderr)
                self.assertEqual(resultado.returncode, 0, resultado.stderr)

            def estado():
                return {p: (p.read_bytes(), p.stat().st_mtime_ns)
                        for p in alvo.rglob("*") if p.is_file()}

            instalar("leve")
            inicial = estado()
            instalar("leve")
            self.assertEqual(estado(), inicial)
            self.assertEqual(json.loads(ajustes.read_bytes()), anterior)
            self.assertFalse((alvo / ".prumo").exists())
            self.assertEqual(next(alvo.rglob("CLAUDE.md.*.bak")).read_bytes(), original)
            self.assertTrue(instrucoes.read_bytes().endswith(b"\r\nDepois\r\n"))
            for agente in (".claude", ".codex"):
                for fonte in (PROJETO / "skill").rglob("*.md"):
                    destino = alvo / agente / "skills/prumo" / fonte.relative_to(PROJETO / "skill")
                    self.assertEqual(destino.read_bytes(), fonte.read_bytes())
            instalar("travas")
            completo = estado()
            instalar("travas")
            self.assertEqual(estado(), completo)
            dados = json.loads(ajustes.read_bytes())
            self.assertEqual(dados["env"], anterior["env"])
            self.assertEqual(json.loads(next(alvo.rglob("settings.json.*.bak")).read_bytes()), anterior)
            grupos = dados["hooks"]["PreToolUse"]
            self.assertEqual(grupos[0], anterior["hooks"]["PreToolUse"][0])
            self.assertEqual(len(grupos), 2)
            self.assertEqual(grupos[1]["matcher"], "Agent|mcp__t3-code__delegate_task")
            self.assertEqual(len(grupos[1]["hooks"]), 1)
            self.assertTrue((alvo / ".prumo/travas/prumo_despacho.py").is_file())
            bash = self.bash()
            if bash:
                entrada = {"tool_name": "Agent", "tool_input": {"prompt": "Sem cabeçalho"}}
                resultado = subprocess.run([bash, "-c", grupos[1]["hooks"][0]["command"]],
                                           input=json.dumps(entrada).encode(), capture_output=True)
                self.assertEqual(resultado.returncode, 2, resultado.stderr)
                self.assertIn(b"tipo:", resultado.stderr)

    @staticmethod
    def bash():
        if os.name == "nt":
            git_bash = Path(os.environ.get("ProgramFiles", "C:/Program Files")) / "Git/bin/bash.exe"
            if git_bash.is_file():
                return str(git_bash)
        return shutil.which("bash")

    def test_powershell(self):
        shell = shutil.which("powershell") or shutil.which("pwsh")
        if not shell:
            self.skipTest("PowerShell indisponível")
        self.ensaiar([shell, "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", "./instalar.ps1"])

    def test_shell(self):
        shell = self.bash()
        if not shell:
            self.skipTest("Bash indisponível")
        self.ensaiar([shell, "./instalar.sh"])
