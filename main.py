import random
numero_secreto = random.rANDINT(1,10)

Print("jogo:  adivinhe o numero!")
print("estou pensando em um numero de 1 a 10...")

tentativa==int(input("qual é o numero?"))

if tentativa== numero_secreto:
    print("voce acertou!")
else:
    print("errou!") 
    print("o numero era:", numero_secreto)
