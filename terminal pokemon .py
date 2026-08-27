print('BATALHA DE POKÉMON')
print('lutar')
print('tentar capturar')
print('fugir')

opcao = int(input('escolha uma opção:'))

if opcao==1:
    print('voce venceu a batalha e ganhou xp')
elif opcao==2:
    print('nao e possivel capturar o pokemon com a vida cheia (full life)')
elif opcao==3:
    print('nao e possivel fugir da batalha')