idades = [10, 20, 35, 13, 15, 49]
maiorIdade = []
menorIdade = []

for idade in idades:
    if idade < 18:
        menorIdade.append(idade)
    else:
        maiorIdade.append(idade)

print(maiorIdade)
print(menorIdade)