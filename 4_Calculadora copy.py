
# -------------------------- calculadora --------------------------
##############################################
def pedir_opcao():
    opcao=int(input('Opção: '))
    while opcao<1 or opcao>9:
        print(('⚠️   Opção inválida! ⚠️').center(100))
        print('Introduza uma das opções supra'.center(100))
        opcao=int(input('Opção: '))
    return opcao
################################################

def area_peri():
    print('🟦  Área e perímetro de um quadrilátero 🟦'.center(100))
    x=float(input('Insira o valor correspondente a um lado do quadrilátero: '))
    while x<1:
        print('⚠️  Medida inválida ⚠️'.center(100))
        print('')
        x=float(input('Insira o valor correspondente a um lado do quadrilátero: '))
    y=float(input('Insira o outro valor correspondente a um lado do quadrilátero: '))
    while y<1:
        print('⚠️  Medida inválida ⚠️'.center(100))
        print('')
        y=float(input('Insira o outro valor correspondente a um lado do quadrilátero: '))
    P=x*2+y*2
    A=x*y
    print('')
    print(f'Perímetro = {P:.2f}  |  Área = {A:.2f}')

def conversor():
    print('💱  Conversor de Moeda 💱'.center(100))
    print('')
    euros=float(input('Insira o número de euros: '))
    moeda=input('Insira a moeda para a conversão: ')
    cambio=float(input('Insira a taxa de câmbio: '))
    print(f'Ao valor {euros} euros correspondem {euros*cambio:.2f} {moeda}')

def calc_imc():
    print('⚖️  Cálculo do IMC ⚖️'.center(100))
    kg=float(input('Introduza o seu peso em kg: '))
    h=float(input('Introduza a sua altura em m: '))
    IMC=kg/h**2
    if IMC<18.5:
        print('Está abaixo do peso recomendado!')
    elif IMC>=18.5 and IMC<25:
        print('Está com peso normal!')
    elif IMC>=25 and IMC<30:
        print('Está com peso a mais!')
    elif IMC>=30 and IMC<40:
        print('Está obeso!')
    else:
        print('Está com obesidade mórbida! Visite o seu médico!')

def num_primo():
    print('🔍  Verificar se é número primo 🔍'.center(100))
    while True:
        x=int(input('Introduza um número inteiro maior que 1: '))
        if x<=1:
            print('⚠️  Número inválido ⚠️')
            continue
        for divisor in range (2,x):
            if x%divisor==0:
                print(f'{x} não é um número primo porque é divisível por {divisor}')
                break
        else:
            print(f'{x} é um número primo')
        break

def tipo_triangulo():
    print('🔺  Tipo de triângulo🔺'.center(100))
    print('')
    primeiro=int(input('Introduza a medida do primeiro lado de triângulo: '))
    while primeiro<=0:
        print('⚠️  Medida inválida ⚠️'.center(100))
        primeiro=int(input('Introduza a medida do primeiro lado de triângulo: '))

    segundo=int(input('Introduza a medida do segundo lado de triângulo: '))
    while segundo<=0:
        print('⚠️  Medida inválida ⚠️'.center(100))
        segundo=int(input('Introduza a medida do segundo lado de triângulo: '))

    terceiro=int(input('Introduza a medida do terceiro lado de triângulo: '))
    while terceiro<=0:
        print('⚠️  Medida inválida ⚠️'.center(100))
        terceiro=int(input('Introduza a medida do terceiro lado de triângulo: '))
    print('')
    if primeiro==segundo==terceiro: 
        print ('***  TRIÂNGULO EQUILÁTERO  ***'.center(100))
    elif primeiro!=segundo!=terceiro:
        print ('***  TRIÂNGULO ESCALENO  ***'.center(100))
    else:
        print ('***  TRIÂNGULO ISÓSCELES  ***'.center(100))

def media_classif():
    print('🎓  Cálulo da média e classificação 🎓'.center(100))
    nome=input('Introduza o seu nome: ')
    print('')
    n_disciplinas=int(input('Quantas disciplinas pretende inserir? '))
    disciplinas=[]
    notas=[]
    for i in range(1, n_disciplinas+1):
        disciplina=input(f'Nome da disciplina {i}: ')
        nota=float(input(f' - Nota de {disciplina}: '))
        while nota<0 or nota>20:
            print('⚠️   Nota inválida ⚠️'.center(100))
            nota=float(input(f' - Nota de {disciplina}: '))
        disciplinas.append(disciplina)
        notas.append(nota)
    media=sum(notas)/n_disciplinas
    classificacao=0
    if 0<=media<5:
        classificacao='MAU'
    elif 5<=media<10:
        classificacao='INSUFICIENTE'
    elif 10<=media<14:
        classificacao='SUFICIENTE'
    elif 14<=media<18:
        classificacao='BOM'
    else:
        classificacao='MUITO BOM'
    print('')
    print('📒 RESUMO 📒'.center(100))
    print('Disciplinas e respetivas notas:')
    print('')
    for i in range(len(disciplinas)):
        print(f'{disciplinas[i]} - {notas[i]}')
    print('')
    print(f'{nome}, a média das {n_disciplinas} disciplinas que introduziu é: {media:.1f}')
    print(f'A sua classificação é: {classificacao}')

def analise_notas():
    print('📈  Análise de notas 📈'.center(100))
    lista_notas=[]
    qnt_notas=int(input('Quantas notas pretende inserir? '))
    print('')
    for qnt_notas in range(1,qnt_notas+1):
        notas=float(input(f'Intoduza a nota {qnt_notas}: '))
        while notas<0 or notas>20:
            print ('⚠️   Nota inválida ⚠️')
            notas=float(input(f'Intoduza a nota {qnt_notas}: '))
        lista_notas.append(notas) 
    print('')
    print(f'Foram introduzidas {len(lista_notas)} notas')
    print(lista_notas)
    print('A nota mais alta introduzida é: ',max(lista_notas))
    print('O índice da nota mais alta é: ',lista_notas.index(max(lista_notas)))
    print('A nota 20 foi introduzida -', 20 in lista_notas)
    print('A nota não 0 foi introduzida -', 0 not in lista_notas)
    print('A soma das notas introduzidas é: ',sum(lista_notas)) 
    print(f'A média das notas introduzidas é: {sum(lista_notas)/len(lista_notas):.2f}')
    print('A lista ordenada é: ',sorted(lista_notas))

def tabuada():
    print('#️⃣  Tabuada #️⃣'.center(100))
    num = int(input('Introduza um número: '))
    for fator in range(1, 11):
        print(f'{num} * {fator} = {num*fator}')

def par_impar():
    print('⁉️  Pares e Ímpares ⁉️'.center(100))
    soma_npar=0
    soma_nimpar=0
    num=int(input('Insira um número inteiro: '))
    while num!=0:
        if num%2==0:
            soma_npar=soma_npar+1
        else:
            soma_nimpar=soma_nimpar+1
        num=int(input('Insira um número inteiro: '))
    print(f'Foram introduzidos {soma_npar} números pares e {soma_nimpar} números ímpares')

def executar(funcao):
    while True:
        funcao()
        if not continuar():
            break

############################################
def continuar():
    continuar=input('Deseja continuar? (S/s): ')
    print('')
    return continuar in ['S', 's']
############################################


# -------------------------- calculadora --------------------------
print('='*100)
print('🔢  CALCULADORA 🔢'.center(100))
print('='*100)
print('')
print('1: Área e perímetro de um quadrilátero🟦')
print('2: Conversor de Moeda💱')
print('3: Cálculo do IMC⚖️')
print('4: Verificar se é número primo🔍')
print('5: Tipo de triângulo🔺')
print('6: Cálulo da média e classificação🎓')
print('7: Análise de notas📈')
print('8: Tabuada#️⃣')
print('9: Pares e Ímpares⁉️')
print('')

opcao=pedir_opcao()
match opcao:
    case 1: executar(area_peri)
    case 2: executar(conversor)
    case 3: executar(calc_imc)
    case 4: executar(num_primo)
    case 5: executar(tipo_triangulo)
    case 6: executar(media_classif)
    case 7: executar(analise_notas)
    case 8: executar(tabuada)
    case 9: executar(par_impar)