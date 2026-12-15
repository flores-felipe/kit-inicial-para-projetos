"""Jornal diário dos agentes.
  python ferramentas/jornal.py vez     -> quem estuda hoje (rodízio de 3 grupos)
  python ferramentas/jornal.py criar   -> cria o esqueleto do jornal de hoje em cofre/00-Inbox/Jornal/
O estudo em si é feito por um agente (Professor) com o Claude; este script só organiza."""
import datetime
import sys
from comum import COFRE, ler_frontmatter


def agentes_estudando():
    lista = []
    for p in sorted((COFRE / "20-Agentes").glob("*.md")):
        c, _ = ler_frontmatter(p)
        if c.get("tipo") == "agente" and c.get("status") in ("matriculado", "estudando", "aprovado", "formado"):
            lista.append(p.stem)
    return lista


def quem_hoje():
    ag = agentes_estudando()
    if not ag:
        return []
    grupos = [ag[i::3] for i in range(3)]
    return grupos[datetime.date.today().toordinal() % 3]


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else "vez"
    hoje = quem_hoje()
    if cmd == "vez":
        print("Estudam hoje:", ", ".join(hoje) or "(ninguém: crie agentes em cofre/20-Agentes)")
        return 0
    if cmd == "criar":
        dia = datetime.date.today().isoformat()
        pasta = COFRE / "00-Inbox" / "Jornal"
        pasta.mkdir(parents=True, exist_ok=True)
        arq = pasta / f"{dia}.md"
        if arq.exists():
            print("O jornal de hoje já existe.")
            return 0
        itens = "\n".join(f"### [[{n}]]\nTema: (escolhido pelo caderno e pelos erros recentes)\nResumo com palavras próprias (3 a 5 linhas):\nFonte (título, endereço, data, licença):\nConfiança: \n" for n in hoje)
        arq.write_text(
            f"---\ntipo: jornal\nstatus: ativo\ncriado: {dia}\ntags: [jornal]\n---\n# Jornal de {dia}\n\n"
            "## O que deu errado ontem\n(até 5 alertas AMARELO/VERMELHO dos sinais de ontem, uma linha cada)\n\n"
            f"## Estudos de hoje\n{itens}\n## Lição do SI Brain\n(uma lição; se o mesmo erro apareceu em 2 projetos, uma PROPOSTA de regra para o dono aprovar)\n",
            encoding="utf-8")
        print("Criado", arq.name)
        return 0
    print("Comandos: vez | criar")
    return 1


if __name__ == "__main__":
    sys.exit(main())
