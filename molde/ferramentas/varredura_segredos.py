"""Varredura do Guardião antes de commit/push: procura segredos e dados pessoais.
Uso:  python ferramentas/varredura_segredos.py
Código de saída 1 = achou algo (VERMELHO): não suba nada."""
import re
import sys
from pathlib import Path
from comum import RAIZ

IGNORAR = {".git", "node_modules", "dados-operacao", "__pycache__"}
ARQUIVOS_PROIBIDOS = (".env", "id_rsa", ".pem", ".pfx", ".p12", ".key", ".npmrc", "credentials.json", "token.json")
PADROES = {
    "chave de API (sk-...)": r"sk-[A-Za-z0-9_-]{20,}",
    "chave AWS": r"AKIA[0-9A-Z]{16}",
    "token GitHub": r"gh[pousr]_[A-Za-z0-9]{30,}",
    "chave privada": r"-----BEGIN [A-Z ]*PRIVATE KEY-----",
    "senha escrita no texto": r"(?i)\b(senha|password|passwd|secret)\s*[:=]\s*['\"]?[^\s'\"<>]{6,}",
    "CPF": r"\b\d{3}\.\d{3}\.\d{3}-\d{2}\b",
    "e-mail": r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
    "telefone BR": r"\(?\b\d{2}\)?\s?9?\d{4}-\d{4}\b",
}
PERMITIDOS_EMAIL = ("@example.com", "@exemplo.com", "noreply@anthropic.com")


def main():
    achados = []
    for p in RAIZ.rglob("*"):
        if not p.is_file() or IGNORAR & set(p.parts):
            continue
        rel = p.relative_to(RAIZ)
        if p.name.startswith(".env") and p.name != ".env.example" or p.name in ARQUIVOS_PROIBIDOS or p.suffix in (".pem", ".pfx", ".p12", ".key"):
            achados.append(f"{rel}: arquivo que NÃO pode ir ao git")
            continue
        if p.suffix.lower() in (".png", ".jpg", ".glb", ".gltf", ".bin", ".zip", ".ico"):
            continue
        if p.name == "varredura_segredos.py":
            continue
        try:
            texto = p.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        for nome, rx in PADROES.items():
            for m in re.finditer(rx, texto):
                if nome == "e-mail" and m.group(0).lower().endswith(PERMITIDOS_EMAIL):
                    continue
                achados.append(f"{rel}: {nome}")
                break
    if achados:
        print("VERMELHO - achei isto (confira antes de qualquer commit/push):")
        for a in achados:
            print(" -", a)
        return 1
    print("VERDE - nenhum segredo nem dado pessoal encontrado pela varredura automática.")
    print("(A varredura reduz o risco, não zera: leia também o diff.)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
