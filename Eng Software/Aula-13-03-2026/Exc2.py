atemps = 0
user = ''
password = ''

while user != 'carlos' and password != 'aaa' and atemps < 3:
    user = input("Digite seu usuário: ")
    password = input("Digite sua senha: ")
    atemps += 1

if user != 'carlos' and password != 'aaa':
     print("Aguarde 30 minutos e tente novamente.")
else :
     print("Login realizado com sucesso!")