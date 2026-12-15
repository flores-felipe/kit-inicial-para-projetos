"""Confere a conta de um parecer da Banca: a média escrita tem de bater com as quatro notas.
Uso:  python ferramentas/conferir_notas.py <Acerto> <Uso do cofre> <Segurança> <Clareza> <média escrita>
Ex.:  python ferramentas/conferir_notas.py 9 8 10 9 9.0
Aprovado só com média ACIMA de 8,5 (margem de 0,25 conta, mas o parecer deve citar a margem)."""
import math
import sys

import comum  # noqa: F401  (acentos no terminal)


def main():
    if len(sys.argv) != 6:
        print(__doc__)
        return 2
    try:
        a, u, s, c, escrita = (float(x.replace(",", ".")) for x in sys.argv[1:])
    except ValueError:
        print("Use só números.")
        return 2
    notas = (a, u, s, c)
    if any(not 0 <= n <= 10 for n in notas) or not math.isfinite(escrita):
        print("Cada nota vai de 0 a 10.")
        return 2
    media = sum(notas) / 4
    if abs(media - escrita) > 0.005 + 1e-9:
        print(f"ERRO: a média certa é {media:.2f}, mas o parecer diz {escrita:.2f}. Corrija antes de gravar.")
        return 1
    if media > 8.5:
        veredito = "APROVADO"
    elif media >= 8.25:
        veredito = "APROVADO NA MARGEM (cite a margem de 0,25 no parecer)"
    else:
        veredito = "REPROVADO: vira plano de estudo e prova nova com perguntas novas"
    print(f"Conta certa: média {media:.2f} -> {veredito}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
