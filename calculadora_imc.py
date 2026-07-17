from colorama import Fore, Style
print('=' * 40)
print('CALCULADORA IMC'.center(40))
print('=' * 40)
print()
nome = str(input('Olá, qual é o seu nome? '))
print('Seja bem vindo(a) {} !'.format(nome))
while True:
    try:
        peso = float(input('Para calcularmos seu IMC, primeiro digite seu peso: '))
        if peso > 0:
            break
        print('O peso precisa ser maior que zero.')
    except ValueError:
        print('Digite apenas números.')
while True:
    try:
        altura = float(input('Agora, digite sua altura: '))
        if altura > 0:
            break
        print('A altura precisa ser maior que zero.')
    except ValueError:
        print('Digite apenas números.')
imc = peso / altura ** 2
if imc < 18.5:
    print(Fore.RED + f'{nome}, seu IMC é {imc:.2f}. Ele indica que você está abaixo do peso ideal, considere procurar ajuda de um profissional de saúde.'+ Style.RESET_ALL)
elif imc <= 24.9:
    print(Fore.GREEN + f'Parabéns {nome}, seu IMC é {imc:.2f}. Ele indica que você está no peso ideal. Mantenha um estilo de vida ativo e uma alimentação equilibrada.'+ Style.RESET_ALL)
elif imc <= 29.9:
    print(Fore.YELLOW + f'{nome} , seu IMC é {imc:.2f}. Ele indica que você está acima do seu peso ideal, considere procurar ajuda de um profissional de saúde, evitando aumentar o grau de obesidade'+ Style.RESET_ALL)
elif imc <= 34.9:
    print(Fore.YELLOW + f'{nome}, seu IMC é {imc:.2f} e ele indica obesidade grau 1. Procure um profissional de saúde, e ajuste sua alimentação.'+ Style.RESET_ALL)
elif imc <= 39.9:
    print(Fore.RED + f'{nome}, seu IMC é {imc:.2f} e ele indica obesidade grau 2. Procure um profissional de saúde, e ajuste sua alimentação.'+ Style.RESET_ALL)
elif imc >= 40:
    print(Fore.RED + f'{nome}, seu IMC é {imc:.2f}, e ele indica obesidade mórbida, o que requer muita atenção. Procure um profissional de saúde e ajuste sua alimentação.'+ Style.RESET_ALL)
