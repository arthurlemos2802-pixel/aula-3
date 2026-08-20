usuario_login = 'arthurlemos2802@gmail.com'
senha_login = 'Neymar10'

print('=' * 50)
print('Voce esta acessando seu banco')
print('=' * 50)

usuario = str(input('digite o seu email de usuario: '))
senha = str(input('digite sua senha de usuario: '))

if usuario == usuario_login and senha == senha_login:
    print('acesso permitido')
elif usuario == usuario_login and senha != senha_login:
    print('usuario correto, senha incorreta')
elif usuario != usuario_login and senha == senha_login:
    print('usuario ou senha incorretos')
else:
    print('tente novamente apos 5 minutos')
