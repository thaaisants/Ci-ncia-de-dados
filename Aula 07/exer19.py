# Acesso ao Sistema: Peça username e senha. O acesso é permitido se o username for "admin" E a senha for "1234", OU se o username for "convidado" E a senha for "visitante". 

username = input('Username: ')
senha = input('Senha: ')

if (username == 'admin' and senha == '1234') or (username == 'convidado' and senha == 'visitante'):
    print('Acesso permitido!')
else:
    print('Acesso negado!')
