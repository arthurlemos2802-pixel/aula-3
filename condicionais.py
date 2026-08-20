# %%
#  operador de maior
print (10 > 10)
print ( "teste")
# %%
print('b' > 'a')
# operador de igualdade
print(10.0 == 10)
print('@gmail.com' == '@gmail.com.br')
print('a' == 'a')
# operador diferença
print('Goku' != 'Goku')

# %%
if 10 < 2:
    print('bloco if')
elif 10 < 1:
    print('bloco elif')
else:
    print ('bloco else')
# %%
print('[sim]')
print('[não]')

resposta =  str(input('voce ganhou a copa do mundo?'))
if resposta == 'sim' :
    print ('parabens')
elif resposta == 'não':
    print ('volte pra casa chorando')
