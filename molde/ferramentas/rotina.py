"""Capataz: chama os operários em ordem, anota falhas e segue (uma falha não para a fila).
Rode à mão ou agende (veja passos/10). Nunca faz commit, push, download nem apaga nada."""
import datetime
import subprocess
import sys
from comum import DADOS, RAIZ

PASSOS = [
    ("Guardião do cofre", [sys.executable, "ferramentas/verificar.py"]),
    ("Varredura de segredos", [sys.executable, "ferramentas/varredura_segredos.py"]),
    ("Jornal do dia", [sys.executable, "ferramentas/jornal.py", "criar"]),
    ("Relatório de consumo", [sys.executable, "ferramentas/consumo.py", "relatorio"]),
]


def main():
    DADOS.mkdir(exist_ok=True)
    log = DADOS / "rotina.log"
    falhas = 0
    with log.open("a", encoding="utf-8") as f:
        f.write(f"\n=== Rotina {datetime.datetime.now():%Y-%m-%d %H:%M} ===\n")
        for nome, cmd in PASSOS:
            r = subprocess.run(cmd, cwd=RAIZ, capture_output=True, text=True, encoding="utf-8", errors="replace")
            estado = "OK" if r.returncode == 0 else f"FALHOU ({r.returncode})"
            f.write(f"[{estado}] {nome}\n{r.stdout}{r.stderr}")
            print(f"[{estado}] {nome}")
            if r.returncode != 0:
                falhas += 1
                subprocess.run([sys.executable, "ferramentas/sinais.py", "AMARELO", nome,
                                f"passo falhou na rotina de {datetime.date.today()}", "--projeto", "SI Brain", "--operario"],
                               cwd=RAIZ, capture_output=True)
    print("Fim da rotina." if not falhas else f"Fim da rotina com {falhas} falha(s): veja dados-operacao/rotina.log")
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
