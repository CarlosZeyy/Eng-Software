users = []
passwords = []

continuar = "S"
while continuar == "S":
    users.append(input("Digite um nome de usuario: "))
    passwords.append(input("Digite a senha do usuario: "))
    continuar = input("Deseja continuar cadastrando usuario? Digite 'S' para sim: ")

for user in users:
    print(user)

for password in passwords:
    print(password)

print(len(passwords))
print(len(users))

users.append("Leo")
passwords.append("3547905763673")

print(len(passwords))
print(len(users))

print(users)
print(passwords)

users.insert(0, "Lucas")
passwords.insert(0, "248957363973985")

print(len(passwords))
print(len(users))

print(users)
print(passwords)

users.remove("carlos")
print(users)