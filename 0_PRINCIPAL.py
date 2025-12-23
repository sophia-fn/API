# -------------------------- todos --------------------------
def pedir_opcao():
    opcao=int(input('Opção: '))
    while opcao<1 or opcao>9:
        print(('⚠️   Opção inválida! ⚠️').center(100))
        print('Introduza umadas opções supra'.center(100))
        opcao=int(input('Opção: '))
    return opcao

def continuar():
    continuar=input('Deseja continuar? (S/s): ')
    print('')
    return continuar in ['S', 's']

# -------------------------- mercado --------------------------
produtos_merc={ # guarda as info fixas sobre os produtos
    1:('Pão🍞',0.60),
    2:('Ovos (meia dúzia)🥚',2.0),
    3:('Água (1.5L)🚰',0.30),
    4:('Frango do campo (uni.) 🐓',5.0),
    5:('Camarão (1Kg)🦐',13.0),
    6:('Maçãs🍎',1.60),
    7:('Cookies🍪',1.5),
    8:('Gelado de baunilha🍨',2.5),
    9:('Arroz🍚',1.5)
}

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


from datetime import datetime
def imprimir_recibo():
    print('')
    print('🧾 RECIBO DE COMPRA 🧾'.center(100))
    print('')
    data=datetime.now().strftime('%d/%m/%Y %H:%M')
    print(f'Data: {data}')

# -------------------------- loja de roupa --------------------------
produtos_loja={
    # nome do produto, tamanhos, preço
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

# -------------------------- QUIZ --------------------------
temas_quiz={
    1:('Matemática🔣',
        {
            1:[
                ('20+80-30=', ['60', '70', '110', '-110'], 2),
                ('30×10+100=', ['140', '400', '450', '3300'], 2),
                ('9x9+1=', ['19', '80', '90', '82'], 4),
                ('√81=', ['7', '9', '6561', '18'], 2),
                ('-5²=', ['25', '10', '-25', '-10'], 3)],
            2:[
                ('900-3000+500-65=', ['-1165', '-1665', '-1535', '-2665'], 2),
                ('5432x3=', ['16296', '27158', '5435', '16096'], 1),
                ('-80/80x80=', ['7', '-80', '9', '10'], 2),
                ('-4²+(-4)³=', ['80', '48', '-48', '-80'], 4),
                ('50-37%+11=', ['24', '31.5', '42.5', '38.63'], 3)],
            3:[
                ('376x16=', ['5604', '6616', '6016', '392'], 3),
                ('6!-3!=', ['3', '6', '-4320', '714'], 4),
                ('(x-3)²-8+2x=', ['x²+8x+1', 'x²-6x+3', '3x-11', 'x²-4x+1'], 4),
                ('√((6-6x)¹/6)=', ['0', '1-x', '√(1-x)', '√(1+x)'], 3),
                ('3√(x⁰-9x²+3x²/3)=', ['√(3-18x²)', '√(3+36x²)', '√(3-36x²)', '√(3+18x²)'], 1)]
        }),
    2:('Geografia🌍',
        {
            1:[
                ('Qual é a capital de Portugal?', ['Lisboa', 'Porto', 'Coimbra', 'Faro'], 1),
                ('Em que continente fica Cuba?', ['Ásia', 'Europa', 'África', 'América'], 4),
                ('Qual destes é um país?', ['Dubai', 'Madagáscar', 'Vaticano', 'Veneza'], 3),
                ('Qual é o maior oceano?', ['Atlântico', 'Índico', 'Pacífico', 'Ártico'], 3),
                ('Em que país está o Big Ben?', ['Portugal', 'Espanha', 'Reino Unido', 'Itália'], 3)],
            2:[
                ('Qual é a capital da Bulgária?', ['Sófia', 'Bruxelas', 'Buenos Aires', 'Burgas'], 1),
                ('Onde nasce o rio Tejo?', ['Serra da Estrela', 'Lisboa', 'Serra de Albarracín', 'Pirineus'], 3),
                ('Qual destes é um rio?', ['Andes', 'Everest', 'Danúbio', 'Alpes'], 3),
                ('Qual destes países NÃO é europeu?', ['Áustria', 'Argentina', 'Suécia', 'Grécia'], 2),
                ('Qual é o maior país do mundo em área?', ['China', 'Canadá', 'Estados Unidos', 'Rússia'], 4)],
            3:[
                ('Qual o ponto mais alto do continente europeu?', ['Monte Elbrus', 'Monte Pico', 'Monte Branco', 'Monte Everest'], 1),
                ('Que país não faz parte do Reuno Unido?', ['País de Gales', 'Irlanda', 'Irlanda do Norte', 'Inglaterra'], 2),
                ('Qual é o deserto mais seco do mundo?', ['Saara', 'Kalahari', 'Atacama', 'Gobi'], 3),
                ('Qual é o rio mais longo do mundo?', ['Nilo', 'Amazonas', 'Yangtzé', 'Mississípi'], 2),
                ('Qual o país com o maior número de ilhas?', ['Suécia', 'Noruega', 'Filândia', 'Indonésia'], 2)]
        }),
    3:('História✒️',
        {
            1:[
                ('Que civilização criou as pirâmides do Egito?', ['Egípcios', 'Gregos', 'Romanos', 'Maias'], 1),
                ('Quem descobriu o Brasil?', ['Vasco da Gama', 'Cristóvão Colombo', 'Pedro Álvares Cabral', 'Magalhães'], 3),
                ('Qual foi a primeira capital de Portugal?', ['Lisboa', 'Porto', 'Guimarães', 'Guarda'], 3),
                ('A Primeira Guerra Mundial começou em:', ['1910', '1914', '1918', '1920'], 2),
                ('A Segunda Guerra Mundial terminou em:', ['1940', '1943', '1945', '1950'], 3)],
            2:[
                ('Qual o nome do famoso anfiteatro romano de gladiadores?', ['Partenon', 'Coliseu', 'Panteão', 'Fórum'], 1),
                ('A Grande Muralha da China foi contruída para se protegerem de...', ['Inundações', 'Invasões', 'Animais Selvagens', 'Tsunamis'], 2),
                ('Que país presenteou a Estátua da Liberdade aos EUA?', ['Inglaterra', 'França', 'Portugal', 'Alemanha'], 2),
                ('Quem foi o primeiro homem a pisar a Lua?', ['Yuri Gagarin', 'Buzz Aldrin', 'Neil Amstrong', 'Alan Shepard'], 3),
                ('Em que ano ocorreu o ataque terrorista de 11 de setembro?', ['2000', '2001', '2002', '1999'], 2)],
            3:[
                ('Quem foi o imperador francês que se coroou a si próprio?', ['Luís XIV', 'Napoleão', 'Carlos Magno', 'Ricardo Coração de Leão'], 2),
                ('Que civilização é creditada por ter inventado a roda?', ['Antiga Mesopotâmia', 'Antigo Egito', 'Antiga Grécia', 'Antiga China'], 1),
                ('Que povo construiu Machu Picchu?', ['Ateca', 'Inca', 'Grego', 'Romano'], 2),
                ('Quem inventou a World Wide Web (WWW)?', ['Douglas Engelbart', 'Alan Turing', 'Tim Berners-Lee', 'Ray Tomlinson'], 3),
                ('Que civilização criou a democracia?', ['Egípcia', 'Romana', 'Atenience', 'Persa'], 3)]
        }),
    4:('Ciência🔬',
        {
            1:[
                ('Que astro é o centro do sistema solar?', ['Lua', 'Terra', 'Júpiter', 'Sol'], 4),
                ('Que força nos mantém presos à Terra?', ['Atrito', 'Gravidade', 'Magnetismo', 'Inércia'], 2),
                ('Qual é o maior órgão do corpo humano?', ['Coração', 'Pele', 'Fígado', 'Pulmões'], 2),
                ('Que partícula tem carga negativa?', ['Protão', 'Neutrão', 'Electrão', 'Fóton'], 3),
                ('Qual é o maior osso do corpo humano?', ['Fémur', 'Tíbia', 'Úmero', 'Rádio'], 1)],
            2:[
                ('Que parte da planta faz a fotossíntese?', ['Raiz', 'Caule', 'Folha', 'Flor'], 3),
                ('Que cientista descobriu a penicilina?', ['Darwin', 'Fleming', 'Curie', 'Pasteur'], 2),
                ('Qual é a função principal dos glóbulos vermelhos?', ['Defender o organismo', 'Transportar oxigénio', 'Coagular o sangue', 'Produzir hormonas'], 2),
                ('Qual é o planeta com maior número de luas conhecidas?', ['Júpiter', 'Marte', 'Neptuno', 'Saturno'], 1),
                ('Qual é a unidade básica da vida?', ['Átomo', 'Célula', 'Molécula', 'Tecido'], 2)],
            3:[
                ('Quem formulou a teoria da relatividade?', ['Newton', 'Einstein', 'Tesla', 'Bohr'], 2),
                ('Qual é o principal gás presente na atmosfera de Marte?', ['Nitrogénio', 'Oxigénio', 'Dióxido de carbono', 'Metano'], 3),
                ('Qual é a parte do cérebro responsável pela coordenação motora?', ['Amígdala', 'Hipotálamo', 'Córtex pré-frontal', 'Cerebelo'], 4),
                ('Qual é a unidade de carga elétrica?', ['Volt', 'Ampere', 'Coulomb', 'Watt'], 3),
                ('Que elemento químico é essencial na formação da hemoglobina?', ['Cálcio', 'Ferro', 'Magnésio', 'Zinco'], 2)]
        }),
    5:('Desporto👟',
        {
            1:[
                ('Quantos jogadores tem uma equipa de futebol em campo?', ['9', '10', '11', '12'], 3),
                ('Em que desporto se usa uma bola laranja e cesto?', ['Futebol', 'Basquetebol', 'Voleibol', 'Ténis'], 2),
                ('Em que desporto há um ringue e luvas?', ['Boxe', 'Rugby', 'Hóquei', 'Andebol'], 1),
                ('Qual destes clubes de futebol é de Portugal?', ['Barcelona', 'Benfica', 'Juventus', 'Bayern'], 2),
                ('Que desporto é jogado na competição Tour de France?', ['Ténis', 'Atletismo', 'Natação', 'Ciclismo'], 4)],
            2:[
                ('Quantos minutos tem um jogo de futebol (tempo regulamentar)?', ['60', '80', '90', '100'], 3),
                ('Que país ganhou o Mundial de 2016 de futebol?', ['Portugal', 'França', 'Brasil', 'Alemanha'], 1),
                ('Qual atleta é conhecido como "O Rei do Futebol"', ['Pelé', 'Messi', 'Cristiano Ronaldo', 'Neymar'], 1),
                ('Em que ano foi realizado o primeiro Mundial de Futebol FIFA?', ['1920', '1930', '1940', '1950'], 2),
                ('Em que desporto existe a posição chamada libero?', ['Rugby', 'Corfebol', 'Polo Aquático', 'Voleibol'], 4)],
            3:[
                ('Quantas voltas tem normalmente uma maratona em pista de 400m?', ['100', '105', '110', '120'], 3),
                ('Quem é conhecido como "The King" no basquetebol?', ['Jordan', 'LeBron James', 'Kobe', 'Magic'], 2),
                ('Quantos sets é preciso vencer num jogo de voleibol?', ['2', '3', '4', '5'], 2),
                ('Qual a distância oficial de uma maratona?', ['21,097 km', '30 km', '40 km', '42,195 km'], 4),
                ('Qual o país com mais Mundiais de futebol conquistados?', ['Itália', 'Alemanha', 'Brasil', 'Argentina'], 3)]
        })
}

def inicio_quiz():
    print('')
    print('Quiz 1: Matemática🔣')
    print('Quiz 2: Geografia🌍')
    print('Quiz 3: História✒️')
    print('Quiz 4: Ciência🔬')
    print('Quiz 5: Desporto👟')

def pedir_quiz():
    n_quiz=int(input('Introduza o Quiz que pretende: '))
    while n_quiz<1 or n_quiz>5:
        print(('⚠️   Opção inválida! ⚠️').center(100))
        print('Introduza um dos quizzes supra'.center(100))
        n_quiz=int(input('Quiz: '))
    return n_quiz

def pedir_nivel():
    print('')
    print('Nível 1 (Fácil)')
    print('Nível 2 (Médio)')
    print('Nível 3 (Difícil)')
    nivel=int(input('Introduza o nível que deseja: '))
    while nivel<1 or nivel>3:
        print(('⚠️   Nível inválido! ⚠️').center(100))
        nivel=int(input('Introduza o nível que deseja: '))
    return nivel

def pedir_resposta(n_quiz, nivel):
# 2 elementos --> [tema , (nivel, questão...)]   --->   [0 , 1]
    perguntas=temas_quiz[n_quiz][1][nivel]
    pontos=0
    for questao, opcoes, resp in perguntas:
        print('')
        print(questao)
        print(f'  1. {opcoes[0]}')
        print(f'  2. {opcoes[1]}')
        print(f'  3. {opcoes[2]}')
        print(f'  4. {opcoes[3]}')
        resp_dada=int(input('Resposta: '))
        while resp_dada<1 or resp_dada>4:
            print('⚠️   Resposta inválida! ⚠️'.center(100))
            resp_dada=int(input('Resposta: '))
        if resp_dada==resp:
            print('Resposta certa!✅')
            pontos=pontos+20
        else:
            print(f'Resposta errada!❌ A correta é: {opcoes[resp-1]}')
    return pontos

# -------------------------- calculadora --------------------------
def area_peri():
    print('----- 🟦  Área e perímetro de um quadrilátero 🟦  -----'.center(100))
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
    print('----- 💱  Conversor de Moeda 💱  -----'.center(100))
    print('')
    euros=float(input('Insira o número de euros: '))
    moeda=input('Insira a moeda para a conversão: ')
    cambio=float(input('Insira a taxa de câmbio: '))
    print(f'Ao valor {euros} euros correspondem {euros*cambio:.2f} {moeda}')

def calc_imc():
    print('----- ⚖️  Cálculo do IMC ⚖️  -----'.center(100))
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
    print('----- 🔍  Verificar se é número primo 🔍 -----'.center(100))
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
    print('----- 🔺  Tipo de triângulo🔺  -----'.center(100))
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
    print('----- 🎓  Cálulo da média e classificação 🎓  -----'.center(100))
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
    print('----- 📈  Análise de notas 📈  -----'.center(100))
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
    print('----- #️⃣  Tabuada #️⃣  -----'.center(100))
    num = int(input('Introduza um número: '))
    for fator in range(1, 11):
        print(f'{num} * {fator} = {num*fator}')

def par_impar():
    print('----- ⁉️  Pares e Ímpares ⁉️  -----'.center(100))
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


# **************************** principal ****************************
while True:
    print('')
    print('='*100)
    print('»» MENU MULTIFUNÇÕES ««'.center(100))
    print('✨ Developed by Sofia Nogueira ✨'.center(100))
    print('='*100)
    print('')
    print('Opção 1: Ir ao mercado🧺')
    print('Opção 2: Loja de roupa🧶')
    print('Opção 3: QUIZ❔')
    print('Opção 4: Calculadora🔢')
    print('Opção 5: Contagem decrescente até o aniversário🎂')
    print('Opção 6: Pedra, papel ou tesoura🎮')
    print('Opção 7: Sair')
    print('')
    n_opcao=int(input('Opção: '))
    print('')

    # opções --------------------------
    match n_opcao:
    # -------------------------- mercado --------------------------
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

            lista_produtos_merc=[]
            while True:
                opcao=pedir_opcao()
                qnt=pedir_qnt()
                lista_produtos_merc.append((qnt, opcao))
                print('')
                if not continuar():
                    break
                else:
                    continue
            
            print('')
            imprimir_recibo()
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

    # -------------------------- loja de roupa --------------------------
        case 2:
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
                opcao=pedir_opcao()
                tamanho=pedir_tamanho(opcao)
                if tamanho=='Aquisição cancelada':
                    print('')
                    if not continuar():
                        break
                    else:
                        continue
                qnt=pedir_qnt()
                lista_roupa.append((opcao, tamanho, qnt))
                print('')
                if not continuar():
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

    # -------------------------- QUIZ --------------------------
        case 3:
            print('='*100)
            print("❔  IT'S QUIZ TIME! ❔".center(100))
            print(' Hora de testar os teus conhecimentos! '.center(100))
            print('='*100)
            inicio_quiz()
            pontos={}
            lista_quiz=[]
            total_pontos=0
            resumo=[]
            while True:
                n_quiz=pedir_quiz()
                nivel=pedir_nivel()
                tema=temas_quiz[n_quiz][0]
                print('')
                print(f'===== Quiz de {tema} - Nível {nivel} ====='.center(100))

                lista_quiz.append((n_quiz, nivel)) 
                pontos=pedir_resposta(n_quiz, nivel)
                total_pontos=total_pontos+pontos
                resumo.append((tema, nivel, pontos))
                print('')
                print(f'A sua pontuação neste quiz é de: {total_pontos}/100!'.center(100))
                if total_pontos>70:
                    print('===== 🎉 Muitos parabéns! Ótima pontuação!🎉 ====='.center(100))
                else:
                    print('===== 🙃 Não te preocupes! Quizzes não são tudo!🙃 ====='.center(100))
                if not continuar():
                    print('')
                    print('🧾 RESUMO DOS QUIZZES 🧾'.center(100))
                    print('')
                    for tema, nivel, pontos in resumo:
                        print(f'Quiz de {tema} - Nível {nivel} | Pontuação: {pontos}/100')
                    break
                else:
                    inicio_quiz()
                    continue

    # -------------------------- calculadora --------------------------
        case 4:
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

    # -------------------------- decrescente anos  --------------------------
        case 5:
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

    # -------------------------- QUIZ --------------------------
        case 6:
            import random
            print('='*100)
            print('🎮 PEDRA, PAPEL OU TESOURA 🎮'.center(100))
            print('='*100)
            jogadas=['pedra✊', 'papel🖐️', 'tesoura✌️']
            print('1: Pedra🪨 ✊')
            print('2: Papel📃🖐️')
            print('3: Tesoura✂️ ✌️')
            print('')
            qnt=int(input('Quantas vezes quer jogar? '))
            while True:
                if qnt<1:
                    print('⚠️  Quantidade inválida ⚠️'.center(100))
                    qnt=int(input('Quantas vezes quer jogar? '))
                elif qnt>9:
                    print('Tanta vez? Um pouco menos...')
                    qnt=int(input('Quantas vezes quer jogar? '))
                else:
                    break
            print('Pronto(a)?!')
            vit_jogador=0
            vit_comp=0
            empate=0

            for i in range(0,qnt):
                jogador=int(input('Pedra, papel ou tesoura!?  '))
                while jogador<1 or jogador>3:
                    print('⚠️  Jogada inválida ⚠️'.center(100))
                    jogador=int(input('Pedra, papel ou tesoura!?  '))
                computador=random.choice([1,2,3])
                print(f'O computador jogou: {jogadas[computador-1]}')
                if jogador==computador:
                    print('Empate!'.center(100))
                    empate=empate+1
                elif (jogador==1 and computador==3) or (jogador==2 and computador==1) or (jogador==3 and computador==2):
                    print('----- 🎉Ganhaste!🎉 -----'.center(100))
                    vit_jogador=vit_jogador+1
                else:
                    print('----- 🎉Ganhei!🎉 -----'.center(100))
                    vit_comp=vit_comp+1

            print('')
            print('='*100)
            print('🏆  RESULTADO FINAL 🏆'.center(100))
            print('')
            print(f'{vit_jogador} - {vit_comp}'.center(100))
            if vit_jogador>vit_comp:
                print('🎉 PARABÉNS, GANHASTE! 🎉'.center(100))
            elif vit_jogador<vit_comp:
                print('💻 O COMPUTADOR GANHOU! 💻'.center(100))
            else:
                print('🤝EMPATE! 🤝'.center(100))

    # ----------------------------------------------------
        case 7:
            print('👋  ATÉ À PRÓXIMA! 👋'.center(100))
            break
        case _:
            print(('⚠️   Opção inválida! ⚠️').center(100))
            print('Introduza uma opççao entre 1 e 9'.center(100))
            n_opcao=int(input('Opção: '))
            print('')