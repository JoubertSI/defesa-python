"""Experimentos locais. Todas as entradas são constantes fictícias."""
from hashlib import sha256
from pathlib import Path
from tempfile import mkdtemp

from cryptography.fernet import Fernet

AMOSTRA = b"pedido,produto,unidades\n001,caderno,3\n002,caneta,5\n"
TECLAS = ("D", "I", "O", "[ENTER]")
AVISO = "SIMULAÇÃO DE RESGATE | Acesso ficticiamente bloqueado. Nenhum pagamento.\n"


def avaliar(eventos):
    """Correlaciona sinais sintéticos de um único processo em uma sessão."""
    sinais = set(eventos)
    if {"entrada", "registro", "saida_bloqueada"} <= sinais:
        return "INVESTIGAR"
    return "SEM CORRELACAO"


def executar(pasta):
    pasta.mkdir(exist_ok=True, parents=True)
    destino = Path(mkdtemp(prefix="ensaio-", dir=pasta))
    # O conteúdo vem apenas da constante acima. Nenhum arquivo externo é lido.
    (destino / "original.csv").write_bytes(AMOSTRA)
    cofre = Fernet(Fernet.generate_key())
    token = cofre.encrypt(AMOSTRA)
    (destino / "aviso.txt").write_text(AVISO, encoding="utf-8")
    recuperado = cofre.decrypt(token)
    if recuperado != AMOSTRA:
        raise ValueError("Falha na recuperação")
    (destino / "recuperado.csv").write_bytes(recuperado)

    linhas = [
        "# Relatório do ensaio", "",
        f"- Amostra de {len(AMOSTRA)} bytes. Token em memória de {len(token)} bytes.",
        f"- SHA-256 original = {sha256(AMOSTRA).hexdigest()}",
        f"- SHA-256 recuperado = {sha256(recuperado).hexdigest()}",
        "- Comparação byte a byte = OK", "",
        "| Cenário fictício | Eventos | Decisão |", "|---|---|---|",
    ]
    cenarios = {
        "Editor": ("entrada", "registro"),
        "Aplicativo desconhecido": ("entrada", "registro", "saida_bloqueada"),
    }
    for nome, eventos in cenarios.items():
        linhas.append(f"| {nome} | {', '.join(eventos)} | {avaliar(eventos)} |")
    log = "Origem sintética | " + " ".join(TECLAS) + "\nE-mail fictício | saída bloqueada no cenário\n"
    (destino / "eventos.txt").write_text(log, encoding="utf-8")
    (destino / "relatorio.md").write_text("\n".join(linhas) + "\n", encoding="utf-8")
    return destino


if __name__ == "__main__":
    local = executar(Path(__file__).resolve().parent / "saida")
    print("Ensaio concluído. Abra", local / "relatorio.md")
