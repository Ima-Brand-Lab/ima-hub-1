"""Testes mecânicos do pacote (projeto sintético, sem dados de cliente, sem custo de modelo).
Rodar: python -I tests/test_pacote.py   (cria pasta temporária própria; não toca o Hub)"""
import json, subprocess, sys, tempfile, unittest, importlib.util
from pathlib import Path

PK = Path(__file__).resolve().parent.parent


def load(name, rel):
    s = importlib.util.spec_from_file_location(name, PK / rel)
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m


hc = load("hc", "handoff/handoff_check.py")
cu = load("cu", "curadoria/curadoria.py")


def git(root, *a):
    return subprocess.run(["git", "-C", str(root), *a], capture_output=True, text=True, check=True).stdout.strip()


def make_project(root):
    (root / "src").mkdir()
    (root / "src/pagina.html").write_text("<h1>Cafe Sintetico</h1>", encoding="utf-8")
    (root / "docs/handoff").mkdir(parents=True)
    git(root, "init", "-q"); git(root, "config", "user.email", "t@t.t"); git(root, "config", "user.name", "t")
    git(root, "add", "."); git(root, "commit", "-qm", "base")
    return git(root, "rev-parse", "--short", "HEAD"), hc.sha12(root / "src/pagina.html")


def handoff_text(commit, sha, extra="", nxt="rodar o teste de layout em src/pagina.html"):
    return f"""---
handoff_schema: 1
id_demanda: sintetica_cafe
projeto: Cafe Sintetico
data: 2026-12-06T12:00
agente: teste
modelo: n/a
ambiente: windows
versao_handoff: 1
substitui: nenhum
dono_de_escrita: agente-a
git_commit: {commit}
git_branch: master
---
## 1. Objetivo
- Briefing: página do café
## 2. Decisões
- Aprovadas: [CONFIRMADO] fundo creme — aprovado pelo cliente sintético
## 3. Estado operacional
- Concluído: [CONFIRMADO] h1 criado
- Pendências: [PENDENTE] responsivo
{extra}
| caminho | tipo | sha256_12 | versão |
|---|---|---|---|
| src/pagina.html | produzido | {sha} | 1 |
## 4. Aprendizados
- Funcionou: [HIPOTESE] fonte serifada ajuda
## 5. Capacidades utilizadas
- Skills: nenhuma
## 6. Continuidade
- **Próxima ação exata:** {nxt}
## 7. Registro de eficiência
- tokens: desconhecido
## 8. Não fazer
- publicar
"""


class T(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.TemporaryDirectory(); self.r = Path(self.d.name)
        self.c, self.s = make_project(self.r)
        self.h = self.r / "docs/handoff/h1.md"

    def tearDown(self):
        self.d.cleanup()

    def run_val(self, text, modo="validar"):
        self.h.write_text(text, encoding="utf-8")
        return hc.validar(self.h, self.r, modo)[0]

    def test_valido(self):
        self.assertEqual(self.run_val(handoff_text(self.c, self.s)), [])

    def test_secao_ausente(self):
        t = handoff_text(self.c, self.s).replace("## 8. Não fazer\n- publicar\n", "")
        self.assertTrue(any("seção ausente" in e for e in self.run_val(t)))

    def test_afirmacao_sem_rotulo(self):
        t = handoff_text(self.c, self.s, extra="- Concluído: header pronto\n")
        self.assertTrue(any("sem rótulo" in e for e in self.run_val(t)))

    def test_segredo(self):
        t = handoff_text(self.c, self.s, extra="- Pendências: [PENDENTE] api_key = abcd1234efgh5678\n")
        self.assertTrue(any("segredo" in e for e in self.run_val(t)))

    def test_hash_diverge_apos_edicao(self):
        self.h.write_text(handoff_text(self.c, self.s), encoding="utf-8")
        (self.r / "src/pagina.html").write_text("<h1>Mudou</h1>", encoding="utf-8")
        self.assertTrue(any("hash diverge" in e for e in hc.validar(self.h, self.r, "retomar")[0]))

    def test_commit_diverge(self):
        self.h.write_text(handoff_text(self.c, self.s), encoding="utf-8")
        (self.r / "novo.txt").write_text("x"); git(self.r, "add", "."); git(self.r, "commit", "-qm", "outro")
        self.assertTrue(any("commit diverge" in e for e in hc.validar(self.h, self.r, "retomar")[0]))

    def test_caminho_absoluto_ou_inexistente(self):
        t = handoff_text(self.c, self.s).replace("| src/pagina.html |", "| C:/x/y.html |")
        self.assertTrue(any("não relativo" in e for e in self.run_val(t)))
        t = handoff_text(self.c, self.s).replace("| src/pagina.html |", "| src/nao.html |")
        self.assertTrue(any("não existe" in e for e in self.run_val(t)))

    def test_proxima_acao_vazia(self):
        self.assertTrue(any("Próxima ação" in e for e in self.run_val(handoff_text(self.c, self.s, nxt=""))))

    def test_retomar_ok_nao_exige_rotulos(self):
        self.h.write_text(handoff_text(self.c, self.s), encoding="utf-8")
        self.assertEqual(hc.validar(self.h, self.r, "retomar")[0], [])

    def test_curadoria_real_valida(self):
        d = json.loads((PK / "curadoria/candidates.json").read_text(encoding="utf-8"))
        self.assertEqual(sum(d["pesos"].values()), 100)
        r = subprocess.run([sys.executable, "-I", str(PK / "curadoria/curadoria.py"), "validar"], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout)

    def test_pontuacao_parcial_sem_faixa_e_bloqueio(self):
        p = {"a": 50, "b": 50}
        self.assertIn("sem notas", cu.pontuar({"criterios": {"a": None, "b": None}}, p))
        out = cu.pontuar({"criterios": {"a": 90, "b": None}}, p)
        self.assertIn("PARCIAL", out); self.assertNotIn("candidato à aprovação", out)
        self.assertIn("85-100", cu.pontuar({"criterios": {"a": 90, "b": 90}}, p))
        self.assertIn("REPROVADO", cu.pontuar({"criterios": {"a": 100, "b": 100}, "bloqueios": ["licenca"]}, p))


if __name__ == "__main__":
    unittest.main(verbosity=2)
