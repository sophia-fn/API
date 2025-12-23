
#####################################
def continuar():
    continuar=input('Deseja continuar? (S/s): ')
    print('')
    return continuar in ['S', 's']
######################################

print('='*100)
print('🎂 CONTAGEM DECRESCENTE ATÉ O ANIVERSÁRIO 🎂'.center(100))
print('='*100)
print('')
from datetime import datetime
while True:
    dia=int(input("Digite o dia do seu aniversário: "))
    while dia<1 or dia>31:
        print('⚠️  Dia inválido ⚠️'.center(100))
        dia=int(input("Digite o dia do seu aniversário: "))
    mes=int(input("Digite o mês do seu aniversário: "))
    while mes<1 or mes>12:
        print('⚠️  Mês inválido ⚠️'.center(100))
        mes=int(input("Digite o mês do seu aniversário: "))

    while mes in [4, 6, 9, 11] and (dia<1 or dia>30):
        print('⚠️  O mês selecionado só tem 30 dias ⚠️'.center(100))
        dia=int(input("Digite o dia do seu aniversário: "))
        while dia<1 or dia>30:
            print('⚠️  Dia inválido ⚠️'.center(100))
            dia=int(input("Digite o dia do seu aniversário: "))
    while mes==2 and (dia<1 or dia>28): # fevereiro (ano comum)
        print('⚠️  Fevereiro só 28 dias (ano comum) ⚠️'.center(100))
        dia = int(input("Digite o dia do seu aniversário: "))

    #obtém a data e guarda nas variáveis
    data_atual=datetime.now().date() #.date --> não conta as horas
    ano_atual=data_atual.year
    #(ano, mes, dia) --> predefinição do sistema
    data_aniv=datetime(ano_atual, mes, dia).date()
    if data_aniv<data_atual: #vê se a data já passou
        data_aniv= datetime(ano_atual+1, mes, dia).date()
    dias_restantes=(data_aniv-data_atual).days #dá o número de dias

    if dias_restantes==0:
        print('🎉  Muitos parabéns! Hoje é o seu aniversário! 🎉'.center(100))
    else:
        print(f'🎉  Faltam {dias_restantes} dias para o seu aniversário!🎉'.center(100))
    print('')
    if not continuar():
        break