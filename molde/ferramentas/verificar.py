"""Guardião do cofre: confere cabeçalho, links e status das notas.
Uso (de dentro da pasta do projeto):  python ferramentas/verificar.py
Diz "Tudo integrado" quando está tudo certo (código de saída 0)."""
import re
import sys
from comum import COFRE, ler_frontmatter, notas

STATUS_AGENTE = {"matriculado", "estudando", "aprovado", "formado", "reprovado"}
STATUS_GERAL = {"ideia", "proposta", "ativo", "pausado", "concluido", "arquivado"}
TIPOS = {"projeto", "agente", "conhecimento", "decisao", "hub", "guia", "sinal", "prova", "parecer", "jornal", "modelo"}


def main():
    todas = notas()
    if not todas:
        print("Não achei nenhuma nota em cofre/. Rode de dentro da pasta do projeto.")
        return 1
    nomes = {p.stem.lower() for p in todas}
    problemas = []
    for p in todas:
        rel = p.relative_to(COFRE)
        modelo = "90-Templates" in p.parts
        campos, corpo = ler_frontmatter(p)
        if not modelo:
            for c in ("tipo", "status", "criado"):
                if c not in campos:
                    problemas.append(f"{rel}: falta o campo '{c}' no cabeçalho")
            if campos.get("tipo") and campos["tipo"] not in TIPOS:
                problemas.append(f"{rel}: tipo '{campos['tipo']}' desconhecido")
            if campos.get("tipo") == "agente" and campos.get("status") not in STATUS_AGENTE:
                problemas.append(f"{rel}: status de agente inválido ({campos.get('status')})")
            if campos.get("tipo") == "projeto" and not campos.get("codigo"):
                problemas.append(f"{rel}: projeto sem o campo 'codigo'")
            if campos.get("tipo") == "agente" and campos.get("status") == "formado" and "ok do dono" not in campos.get("promocao", ""):
                problemas.append(f"{rel}: 'formado' sem 'promocao: ok do dono em AAAA-MM-DD'")
        if modelo:
            continue
        for alvo in re.findall(r"\[\[([^\]|#]+)", re.sub(r"```.*?```|`[^`\n]*`", "", corpo, flags=re.S)):
            if alvo.strip().split("/")[-1].lower() not in nomes:
                problemas.append(f"{rel}: link quebrado [[{alvo.strip()}]]")
    if problemas:
        print(f"{len(problemas)} problema(s):")
        for x in problemas:
            print(" -", x)
        return 1
    print(f"Tudo integrado ({len(todas)} notas conferidas).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
