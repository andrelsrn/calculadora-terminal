def soma(a=0, b=0):
    return a + b


def subtracao(a=0, b=0):
    return a - b


def multiplicacao(a=0, b=0):
    return a * b


def divisao(a=0, b=1):
    if b == 0:
        return "Erro: Divisão por zero"
    return a / b


def validar_numero(valor):
    valor = valor.strip().replace(',', '.')
    try:
        float(valor)
        return True
    except ValueError:
        return False


def pegar_numero(mensagem):
    while True:
        valor = input(mensagem)
        if validar_numero(valor):
            return float(valor)
        else:
            print("Erro: Valor inválido. Por favor, insira um número válido.")

