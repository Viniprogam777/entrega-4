
import os
import ast
import operator


# =====================================
# 1. AUTENTICACAO SEGURA
# =====================================

password = os.getenv("SENHA_LOGIN")


def fazer_login(senha_digitada):

    if password is None:
        print("Login indisponivel: senha nao configurada.")
        return

    if senha_digitada == password:
        print("Login realizado com sucesso!")
    else:
        print("Senha incorreta!")


# =====================================
# 2. CALCULADORA SEGURA
# =====================================

operacoes = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv
}


def calcular(expressao):

    arvore = ast.parse(expressao, mode="eval")

    def avaliar(no):

        if isinstance(no, ast.Expression):
            return avaliar(no.body)

        if isinstance(no, ast.Constant):

            if type(no.value) in (int, float):
                return no.value

            raise ValueError("Numero invalido")

        if isinstance(no, ast.BinOp):

            tipo = type(no.op)

            if tipo not in operacoes:
                raise ValueError("Operacao nao permitida")

            esquerda = avaliar(no.left)
            direita = avaliar(no.right)

            return operacoes[tipo](esquerda, direita)

        raise ValueError("Expressao nao permitida")

    return avaliar(arvore)


# =====================================
# 3. EXECUCAO DO SISTEMA
# =====================================

print("=== SISTEMA SEGURO ===")

expressao = input("Digite uma operacao: ")

try:

    resultado = calcular(expressao)

    print("Resultado:", resultado)

except (ValueError, SyntaxError, ZeroDivisionError) as erro:

    print("Erro:", erro)
