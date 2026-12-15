"""Escrivão dos sinais: grava uma linha no sinal do dia do projeto.
Uso:  python ferramentas/sinais.py VERDE "Guardião" "varri o diff, nada achado" --projeto meu-projeto
Cria cofre/00-Inbox/Sinais/AAAA-MM-DD - <projeto>.md se não existir."""
import argparse
import datetime
import sys
from comum import COFRE

MODELO = """---
tipo: sinal
status: ativo
criado: {dia}
projeto: {projeto}
tags: [sinal]
---
# Sinal de {dia} - {projeto}
Projeto: [[{nota_projeto}]]

## Alertas
"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cor", choices=["VERDE", "AMARELO", "VERMELHO"])
    ap.add_argument("agente")
    ap.add_argument("texto")
    ap.add_argument("--projeto", required=True, help="nome da nota do projeto (ex.: Horta Urbana) ou SI Brain para avisos gerais")
    ap.add_argument("--operario", action="store_true", help="usa [Operário: ...] em vez de [Agente: ...]")
    a = ap.parse_args()
    import re
    a.projeto = re.sub(r"[\\/:*?\"<>|]|\.\.", "", a.projeto).strip()  # só nome de nota, nunca caminho
    if not a.projeto:
        print("Nome de projeto inválido.")
        return 1
    dia = datetime.date.today().isoformat()
    pasta = COFRE / "00-Inbox" / "Sinais"
    pasta.mkdir(parents=True, exist_ok=True)
    arq = pasta / f"{dia} - {a.projeto}.md"
    if not arq.exists():
        arq.write_text(MODELO.format(dia=dia, projeto=a.projeto, nota_projeto=a.projeto), encoding="utf-8")
    marca = "Operário" if a.operario else "Agente"
    with arq.open("a", encoding="utf-8") as f:
        f.write(f"- **{a.cor}** [{marca}: {a.agente}] {a.texto}\n")
    print("Gravado em", arq.name)
    return 0


if __name__ == "__main__":
    sys.exit(main())
