"""Varredura do Guardião antes de commit/push: procura segredos e dados pessoais.
Uso:  python ferramentas/varredura_segredos.py
Código de saída 1 = achou algo (VERMELHO): não suba nada."""
import re
import subprocess
import sys
from comum import RAIZ

IGNORAR = {".git", "node_modules", "dados-operacao", "__pycache__"}
ARQUIVOS_PROIBIDOS = ("id_rsa", ".npmrc", "credentials.json", "token.json")
EXTENSOES_PROIBIDAS = (".pem", ".pfx", ".p12", ".key")
BINARIOS = (".png", ".jpg", ".jpeg", ".gif", ".webp", ".glb", ".gltf", ".bin", ".zip", ".ico")
PADROES = {
    "chave de API (sk-...)": r"sk-[A-Za-z0-9_-]{20,}",
    "chave AWS": r"AKIA[0-9A-Z]{16}",
    "chave Google": r"AIza[0-9A-Za-z_-]{30,}",
    "token GitHub": r"gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,}",
    "chave privada": r"-----BEGIN [A-Z ]*PRIVATE KEY-----",
    "senha ou chave escrita no texto": r"""(?i)(senha|password|passwd|secret|api_?key|access_?token|auth_?token)["']?\s*[:=]\s*(["'][^"'\n<>]{6,}["']|[A-Za-z0-9!@#$%&*_+/=.-]{6,}(?![\w(\[.]))""",
    "CPF": r"\b\d{3}\.\d{3}\.\d{3}-\d{2}\b",
    "e-mail": r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
    "telefone BR": r"\(?\b\d{2}\)?\s?9?\d{4}-\d{4}\b",
}
PERMITIDOS_EMAIL = ("@example.com", "@exemplo.com", "noreply@anthropic.com")


def ignorado_pelo_git(rel):
    try:
        return subprocess.run(["git", "check-ignore", "-q", str(rel)], cwd=RAIZ, capture_output=True).returncode == 0
    except OSError:
        return False


def ler(p):
    dados = p.read_bytes()
    if dados[:2] in (b"\xff\xfe", b"\xfe\xff"):  # UTF-16 (o ">" do PowerShell antigo grava assim)
        return dados.decode("utf-16", errors="replace")
    return dados.decode("utf-8-sig", errors="replace")


def main():
    achados, avisos = [], []
    for p in RAIZ.rglob("*"):
        rel = p.relative_to(RAIZ)
        if not p.is_file() or IGNORAR & set(rel.parts) or p.name == "varredura_segredos.py":
            continue
        nome = p.name.lower()
        eh_env = nome.startswith(".env") and nome != ".env.example"
        if eh_env or nome in ARQUIVOS_PROIBIDOS or p.suffix.lower() in EXTENSOES_PROIBIDAS:
            if ignorado_pelo_git(rel):
                avisos.append(f"{rel}: existe, mas o git ignora (não vai subir)")
            else:
                achados.append(f"{rel}: arquivo que NÃO pode ir ao git")
            continue
        if p.suffix.lower() in BINARIOS:
            continue
        try:
            texto = ler(p)
        except OSError:
            achados.append(f"{rel}: não consegui ler; confira à mão")
            continue
        for tipo, rx in PADROES.items():
            for m in re.finditer(rx, texto):
                if tipo == "e-mail" and m.group(0).lower().endswith(PERMITIDOS_EMAIL):
                    continue
                achados.append(f"{rel}: {tipo}")
                break
    for a in avisos:
        print("Aviso:", a)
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
