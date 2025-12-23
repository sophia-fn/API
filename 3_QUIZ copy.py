
# n_quiz(tema) --> nível
# nível --> questão, opções, resposta
# tupla de 2 elementos --> [tema, (nivel, questão,...)]
# temas_quiz={n_quiz:(tema,{nível:[questão, opções, resposta]})}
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
# tupla de 2 elementos --> [tema , (nivel, questão...)]      --->     [0 , 1]
# temas_quiz={n_quiz:(tema,{nível:[questão, opções, resposta]})}
    perguntas=temas_quiz[n_quiz][1][nivel] # acessa a lista de perguntas do nível escolhido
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

###############################################   
def continuar():
    continuar=input('Deseja continuar? (S/s): ')
    return continuar in ['S', 's']
###############################################


#************************************************************************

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
    tema=temas_quiz[n_quiz][0] # nome do tema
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