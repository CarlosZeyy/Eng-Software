atrasos = int(input("Quantas faltas e/ou atrasos você tem? "))

if atrasos >= 3:
    print("Você está suspenso!")
elif atrasos == 2:
    print("Mais 1 atraso e você será suspenso!")
elif atrasos == 1:
    print("Mais 2 atrasos e você será suspenso!")
else:
    print("Entrada permitida.")

