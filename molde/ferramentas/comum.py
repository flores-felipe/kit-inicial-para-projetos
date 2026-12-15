"""Funções comuns às ferramentas (só biblioteca padrão do Python)."""
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
COFRE = RAIZ / "cofre"
DADOS = RAIZ / "dados-operacao"


def ler_frontmatter(caminho):
    """Devolve (dict, texto_sem_cabecalho). Sem cabeçalho: ({}, texto)."""
    texto = Path(caminho).read_text(encoding="utf-8", errors="replace")
    m = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n?(.*)$", texto, re.S)
    if not m:
        return {}, texto
    campos = {}
    for linha in m.group(1).splitlines():
        if ":" in linha and not linha.startswith((" ", "\t", "#")):
            k, v = linha.split(":", 1)
            campos[k.strip()] = v.strip().strip('"').strip("'")
    return campos, m.group(2)


def notas(pasta=None):
    base = Path(pasta) if pasta else COFRE
    return sorted(p for p in base.rglob("*.md") if "_gabaritos" not in p.parts)
