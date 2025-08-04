from sistema import *

def main_style():
    titulo = 'CALCULADORA'
    return titulo.center(30, '*')

def menu():
    print(main_style())
    print('1 - Soma')
    print('2 - Subtração')
    print('3 - Multiplicação')
    print('4 - Divisão')
    print('5 - Sair')

# Aqui começa o programa principal
while True:
    menu()  # apenas exibe o menu
    opcao = input('Escolha uma opção (1-5): ')
    
    if opcao == '1':
        num1 = pegar_numero('Digite o primeiro número: ')
        num2 = pegar_numero('Digite o segundo número: ')
        resultado = soma(num1, num2)
        print(f'Resultado: {resultado}')
    
    elif opcao == '2':
        num1 = pegar_numero('Digite o primeiro número: ')
        num2 = pegar_numero('Digite o segundo número: ')
        resultado = subtracao(num1, num2)
        print(f'Resultado: {resultado}')
    
    elif opcao == '3':
        num1 = pegar_numero('Digite o primeiro número: ')
        num2 = pegar_numero('Digite o segundo número: ')
        resultado = multiplicacao(num1, num2)
        print(f'Resultado: {resultado}')
    
    elif opcao == '4':
        num1 = pegar_numero('Digite o primeiro número: ')
        num2 = pegar_numero('Digite o segundo número: ')
        resultado = divisao(num1, num2)
        print(f'Resultado: {resultado}')
    
    elif opcao == '5':
        print('Saindo da calculadora. Até mais!')
        break
    
    else:
        print('Opção inválida. Tente novamente.')
