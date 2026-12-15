"""Guardião do cofre: confere cabeçalho, links e status das notas, e o cabeçalho dos agentes.
Uso (de dentro da pasta do projeto):  python ferramentas/verificar.py
Diz "Tudo integrado" quando está tudo certo (código de saída 0)."""
import re
import sys
from comum import COFRE, ler_frontmatter, notas

STATUS_AGENTE = {"matriculado", "estudando", "aprovado", "formado", "reprovado"}
STATUS_GERAL = {"ideia", "proposta", "ativo", "pausado", "concluido", "arquivado"}
TIPOS = {"projeto", "agente", "conhecimento", "decisao", "hub", "guia", "sinal", "prova", "parecer", "jornal", "modelo"}


def problema_no_cabecalho(texto):
    """Diz por que o Claude Code pularia o arquivo de agente (None = está bom). Ele pula sem avisar."""
    m = re.match(r"\A---[ \t]*\n(.*?)\n---[ \t]*(?:\n|\Z)", texto, re.S)
    if not m:
        return "não tem o cabeçalho entre ---"
    campos = {}
    for linha in m.group(1).split("\n"):
        c = re.match(r"([A-Za-z_-]+):(?:[ \t]+(.*))?$", linha)
        if not c:
            continue
        chave, valor = c.group(1), (c.group(2) or "").strip()
        campos[chave] = valor
        if valor[:1] == '"':
            if not re.fullmatch(r'"(?:[^"\\]|\\.)*"', valor):
                return f"o campo {chave} abre aspas e não fecha direito"
        elif valor[:1] == "'":
            if not re.fullmatch(r"'(?:[^']|'')*'", valor):
                return f"o campo {chave} abre aspas e não fecha direito"
        elif valor[:1] not in ("[", "|", ">") and (
            ": " in valor or " #" in valor or valor.endswith(":") or valor[:1] in ("{", "&", "*", "!", "%", "@", "`")
        ):
            return f"o campo {chave} precisa de aspas"
    faltando = [c for c in ("name", "description") if campos.get(c, "") in ("", '""', "''", "null", "~")]
    return f"está sem {' e '.join(faltando)}" if faltando else None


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
    agentes = sorted((COFRE.parent / ".claude" / "agents").rglob("*.md"))
    if not agentes:
        problemas.append("nenhum agente em .claude/agents (copie essa pasta do molde)")
    for arq in agentes:
        motivo = problema_no_cabecalho(arq.read_text(encoding="utf-8-sig", errors="replace"))
        if motivo:
            problemas.append(f"agente {arq.name} não vai carregar: {motivo}")
    if problemas:
        print(f"{len(problemas)} problema(s):")
        for x in problemas:
            print(" -", x)
        return 1
    print(f"Tudo integrado ({len(todas)} notas e {len(agentes)} agentes conferidos).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
