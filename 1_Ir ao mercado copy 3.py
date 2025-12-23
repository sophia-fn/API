def pedir_produto():
    produto_merc=int(input('Produto: '))
    while produto_merc<1 or produto_merc>9:
        print(('⚠️   Opção inválida! ⚠️').center(100))
        print('Introduza um dos produtos supra'.center(100))
        produto_merc = int(input('Produto: '))
    return produto_merc

def pedir_qnt(produto_merc):
    if produto_merc==6:
        qnt=int(input('Introduza a quantidade que deseja (Kg): '))
    else:
        qnt=int(input('Introduza a quantidade que deseja (unidades): '))
    while qnt<1 or qnt>10:
        if qnt<1:
            print(('⚠️   Quantidade inválida! ⚠️').center(100))
            print('')
        elif qnt>10:
            print(('⚠️   Para quantidades acima de 10, só por encomenda! ⚠️').center(100))
            print('')

        
        if produto_merc==6:
            qnt=int(input('Introduza a quantidade que deseja (Kg): '))
        else:
            qnt=int(input('Introduza a quantidade que deseja (unidades): '))
    return qnt

# dicionário para os produtos: guarda as info fixas sobre os produtos
produtos_merc={
    1:("Pão🍞",0.60),
    2:("Ovos (meia dúzia)🥚",2.0),
    3:("Água (1.5L)🚰",0.30),
    4:("Frango do campo (uni.) 🐓",5.0),
    5:("Camarão (1Kg)🦐",13.0),
    6:("Maçãs🍎",1.60),
    7:("Cookies🍪",1.5),
    8:("Gelado de baunilha🍨",2.5),
    9:("Arroz🍚",1.5)
}



n_opcao=int(input('Opção: '))

match n_opcao:
    case 1:
        print('='*100)
        print('🧺 MERCADO DA SOFIA 🧺'.center(100))
        print('='*100)
        print('')
        print('Produto 1: Pão🍞 ...................... 0.60€')
        print('Produto 2: Ovos (meia dúzia)🥚 ........ 2.0€')
        print('Produto 3: Água (1.5L)🚰 .............. 0.30€')
        print('Produto 4: Frango do campo (uni.) 🐓 .. 5.0€')
        print('Produto 5: Camarão (1Kg)🦐 ............ 13.0€')
        print('Produto 6: Maçãs🍎 .................... 1.60€/Kg')
        print('Produto 7: Cookies🍪 .................. 1.5€')
        print('Produto 8: Gelado de baunilha🍨 ....... 2.5€')
        print('Produto 9: Arroz🍚 .................... 1.5€')
        print('')

        lista_produtos_merc=[] # guarda o que comprou
        while True:
            produto=pedir_produto()
            qnt=pedir_qnt(produto)
            lista_produtos_merc.append((qnt, produto))
            print('')
            continuar=input('Deseja comprar mais produtos? (S/s): ')
            if continuar in ['S','s']:
                continue
            else:
                break
        
        print('')
        print('🧾 RECIBO DE COMPRA — MERCADO DA SOFIA 🧾'.center(100))
        print('')
        import datetime as date
        data=date.datetime.now().strftime('%d/%m/%Y %H:%M')
        print(f'Data: {data}')

        total=0
        for qnt, produto in lista_produtos_merc:
            nome, preco_uni=produtos_merc[produto]
            total_produto=preco_uni*qnt
            total=total+total_produto
            print(f'{qnt}x {nome} ........... {total_produto:.2f}€')
        print('')
        print(f'Total: {total:.2f}€'.center(100))

        if total<10:
            desconto=0
        elif 10<=total<20:
            desconto=10
            print(f'Como o seu valor excede os 10€, tem um desconto de {desconto}%')
        elif 20<=total<30:
            desconto=15
            print(f'Como o seu valor excede os 20€, tem um desconto de {desconto}%')
        elif 30<=total:
            desconto=20
            print(f'Como o seu valor excede os 30€, tem um desconto de {desconto}%')

        print('')
        print(f'========== TOTAL A PAGAR: {total-(total*(desconto/100)):.2f}€ =========='.center(100))
        print('')
        print('Obrigado pela sua compra! Volte sempre! 🛒'.center(100))