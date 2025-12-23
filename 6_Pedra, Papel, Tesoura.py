
def continuar():
    continuar=input('Deseja continuar? (S/s): ')
    print('')
    return continuar in ['S', 's']

##############################################################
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