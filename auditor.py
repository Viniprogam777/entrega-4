
import os
import re
import subprocess
import sys
from datetime import datetime


# =====================================
# 1. DEFINIR A APLICACAO
# =====================================

print("=== AUDITORIA DE SEGURANCA ===")

pasta = input(
    "Caminho da aplicacao que sera analisada: "
).strip()

if not os.path.isdir(pasta):
    print("A pasta informada nao existe.")
    sys.exit()

pasta = os.path.abspath(pasta)

print("\nAplicacao selecionada:", pasta)


# =====================================
# 2. EXECUTAR FERRAMENTAS
# =====================================

def executar_comando(comando):

    try:
        resultado = subprocess.run(
            comando,
            capture_output=True,
            text=True,
            timeout=300
        )

        return resultado.stdout + resultado.stderr

    except FileNotFoundError:
        return "Ferramenta nao encontrada."

    except subprocess.TimeoutExpired:
        return "Tempo limite da verificacao excedido."


print("\nVerificando dependencias...")

resultado_dependencias = executar_comando([
    sys.executable,
    "-m",
    "pip_audit",
    "-r",
    os.path.join(pasta, "requirements.txt")
])

print("Verificacao de dependencias concluida.")


print("\nAnalisando codigo Python...")

resultado_codigo = executar_comando([
    sys.executable,
    "-m",
    "bandit",
    "-r",
    pasta,
    "-f",
    "txt"
])

print("Analise de codigo concluida.")


# =====================================
# 3. PROCURAR POSSIVEIS SEGREDOS
# =====================================

print("\nProcurando possiveis segredos...")

padroes = [
    r'password\s*=\s*["\'][^"\']+["\']',
    r'api_key\s*=\s*["\'][^"\']+["\']',
    r'secret_key\s*=\s*["\'][^"\']+["\']'
]

achados_segredos = []

for raiz, pastas, arquivos in os.walk(pasta):

    # Ignorar pastas que nao fazem parte da analise
    pastas[:] = [
        nome for nome in pastas
        if nome not in [
            ".git",
            "__pycache__",
            "venv",
            ".venv"
        ]
    ]

    for nome in arquivos:

        if not nome.endswith(".py"):
            continue

        caminho = os.path.join(raiz, nome)

        try:
            with open(
                caminho,
                "r",
                encoding="utf-8"
            ) as arquivo:

                linhas = arquivo.readlines()

            for numero, linha in enumerate(
                linhas, start=1
            ):

                for padrao in padroes:

                    if re.search(
                        padrao,
                        linha,
                        re.IGNORECASE
                    ):

                        achados_segredos.append(
                            f"{caminho}:{numero}"
                        )

                        break

        except UnicodeDecodeError:
            continue


# =====================================
# 4. GERAR RELATORIO
# =====================================

nome_relatorio = "relatorio_auditoria.md"

with open(
    nome_relatorio,
    "w",
    encoding="utf-8"
) as arquivo:

    arquivo.write("# Relatorio de Auditoria\n\n")

    arquivo.write(
        f"Data: {datetime.now()}\n\n"
    )

    arquivo.write(
        f"Aplicacao analisada: {pasta}\n\n"
    )

    arquivo.write("## 1. Dependencias\n\n")

    arquivo.write("```text\n")
    arquivo.write(resultado_dependencias)
    arquivo.write("\n```\n\n")

    arquivo.write("## 2. Analise de codigo\n\n")

    arquivo.write("```text\n")
    arquivo.write(resultado_codigo)
    arquivo.write("\n```\n\n")

    arquivo.write("## 3. Possiveis segredos\n\n")

    if achados_segredos:

        for achado in achados_segredos:
            arquivo.write(f"- {achado}\n")

    else:
        arquivo.write(
            "Nenhum padrao conhecido foi encontrado.\n"
        )

    arquivo.write("\n## 4. Plano de correcao\n\n")

    arquivo.write(
        "| Achado | Risco | Correcao | Reteste |\n"
    )

    arquivo.write(
        "|---|---|---|---|\n"
    )

    arquivo.write(
        "| Preencher com os achados | "
        "Avaliar | Corrigir | Reexecutar auditoria |\n"
    )


print("\nAuditoria concluida!")
print("Relatorio:", nome_relatorio)
