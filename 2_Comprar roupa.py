
# -------------------------- loja de roupa --------------------------
produtos_loja={
    # produto, tamanhos, preço
    1:('T-Shirt👕',['S','L','XL'],7.0),
    2:('Vestido👗',['L','XL'],13.5),
    3:('Luvas🧤',['L','M','XL'],4.75),
    4:('Camisa👔',['S','XL'],18.7),
    5:('Casaco🧥',['S','L'],20.5),
    6:('Bata🥼',['S','M','L','XL'],8.0),
    7:('Fato de banho👙',['S','M','L'],25.0),
    8:('Calções de banho🩳',['M','L','XL'],19.0),
    9:('Camisola👚',['S','M','L'],12.0)
}

def pedir_produto():
    produto=int(input('Produto: '))
    while produto<1 or produto>9:
        print(('⚠️   Opção inválida! ⚠️').center(100))
        print('Introduza um dos produtos supra'.center(100))
        produto=int(input('Produto: '))
    return produto

def pedir_qnt():
    qnt=int(input('Introduza a quantidade que deseja: '))
    while qnt<1 or qnt>10:
        if qnt<1:
            print(('⚠️   Quantidade inválida! ⚠️').center(100))
        elif qnt>10:
            print(('⚠️   Para quantidades acima de 10, só por encomenda! ⚠️').center(100))
        print('')
        print('')
        qnt=int(input('Introduza a quantidade que deseja: '))
    return qnt

def pedir_tamanho(produto):
    tamanhos_disp=produtos_loja[produto][1]
    while True:
        tamanho=input('Introduza o tamanho que pretende: ').upper()
        if tamanho in tamanhos_disp:
            return tamanho
        else:
            print('')
            print(('⚠️   O tamanho pretendido não se encontra disponível ou é inválido ⚠️').center(100))
            desistir=input('Deseja desistir da compra deste produto? (S/s): ')
            if desistir in ['S', 's']:
                return 'Aquisição cancelada'

import datetime as date
def imprimir_recibo():
    print('')
    print('🧾 RECIBO DE COMPRA — MERCADO DA SOFIA 🧾'.center(100))
    print('')
    data = date.datetime.now().strftime('%d/%m/%Y %H:%M')
    print(f'Data: {data}')


# -------------------------- loja de roupa --------------------------
print('='*100)
print('🧶 LOJA DE ROUPA DA SOFIA 🧶'.center(100))
print('='*100)
print('')
print('Tamanhos: S, M, L, XL')
print('Produto 1: T-Shirt👕')
print('Produto 2: Vestido👗')
print('Produto 3: Luvas🧤')
print('Produto 4: Camisa👔')
print('Produto 5: Casaco🧥')
print('Produto 6: Bata🥼')
print('Produto 7: Fato de banho👙')
print('Produto 8: Calções de banho🩳')
print('Produto 9: Camisola👚')
print('')

lista_roupa=[]
while True:
    produto=pedir_produto()
    tamanho=pedir_tamanho(produto)
    if tamanho=='Aquisição cancelada':
        print('')
        continuar=input('Deseja comprar mais produtos? (S/s): ')
        if continuar in ['S', 's']:
            continue
        else:
            break
    qnt=pedir_qnt() #pedir_qnt() é uma função que pergunta ao utilizador qual a quantidade que quer comprar e devolve esse valor (graças ao return qnt)
    lista_roupa.append((produto, tamanho, qnt)) #se, antes em vez de por qnt, tivesse posto mimi, ficava lista_roupa.append((produto, tamanho, mimi))
    print('')
    continuar=input('Deseja comprar mais produtos? (S/s): ')
    if continuar in ['S', 's']:
        continue
    else:
        break

print('')
imprimir_recibo()
total=0
for produto, tamanho, qnt in lista_roupa:
    nome, _, preco_uni=produtos_loja[produto]
    total_produto=preco_uni*qnt
    total=total+total_produto
    print(f'{qnt}x {nome} ({tamanho}) ........... {total_produto:.2f}€')
if total>=30:
    print('')
    print('🎁 Como o seu valor excedeu os 30€, leva de oferta um par de luvas! 🎁'.center(100))

print('')
print(f'========== TOTAL A PAGAR: {total:.2f}€ =========='.center(100))
print('')
print('Obrigado pela sua compra! Volte sempre! 🛒'.center(100))