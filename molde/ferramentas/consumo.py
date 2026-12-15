"""Economista de tokens (versão simples): mede quanto de cada limite cada tarefa gastou.
Você lê a % de uso no próprio Claude (comando /usage ou tela de uso) no começo e no fim do pedido.
  python ferramentas/consumo.py registrar pesquisa 12 --projeto meu-projeto --inicio 8
  python ferramentas/consumo.py relatorio"""
import argparse
import csv
import datetime
import math
import sys
from collections import defaultdict
from comum import DADOS

ARQ = DADOS / "consumo.csv"
TIPOS = ["visual", "agentes", "dados", "git", "nota", "pergunta", "pesquisa", "jornal", "prova", "outro"]


def numero(texto):
    v = float(texto.replace(",", "."))
    if not math.isfinite(v) or not 0 <= v <= 100:
        raise argparse.ArgumentTypeError("use um número de 0 a 100")
    return v


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("registrar")
    r.add_argument("tipo", choices=TIPOS)
    r.add_argument("pct_final", type=numero)
    r.add_argument("--projeto", required=True)
    r.add_argument("--inicio", type=numero, required=True)
    sub.add_parser("relatorio")
    a = ap.parse_args()
    DADOS.mkdir(exist_ok=True)
    if a.cmd == "registrar":
        if not a.projeto.strip():
            print("Diga o nome do projeto.")
            return 1
        gasto = round(a.pct_final - a.inicio, 2)
        if gasto < 0:
            print("O limite zerou no meio? Registre só se o gasto for positivo.")
            return 1
        novo = not ARQ.exists() or ARQ.stat().st_size == 0
        with ARQ.open("a", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            if novo:
                w.writerow(["data", "projeto", "tipo", "gasto_pct_5h"])
            w.writerow([datetime.date.today().isoformat(), a.projeto, a.tipo, gasto])
        print(f"Registrado: {a.tipo} gastou {gasto}% da janela de 5h.")
        return 0
    if not ARQ.exists():
        print("Ainda não há registros.")
        return 0
    por_tipo = defaultdict(list)
    with ARQ.open(encoding="utf-8") as f:
        for linha in csv.DictReader(f):
            try:
                valor = float(str(linha["gasto_pct_5h"]).replace(",", "."))
                if math.isfinite(valor):
                    por_tipo[linha["tipo"]].append(valor)
            except (KeyError, ValueError):
                continue  # linha estragada não derruba o relatório
    print("Tipo de tarefa | vezes | média % | total %")
    for t, v in sorted(por_tipo.items(), key=lambda x: -sum(x[1])):
        print(f"{t:<14} | {len(v):>5} | {sum(v)/len(v):>7.1f} | {sum(v):>7.1f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
