import random

print("Jogo: Adivinhe o Numero")

numero_secreto = random.randint(1,10)

jogador = float(input("Digite o número:"))

if(jogador == numero_secreto):
    print("Você Ganhou;)")
    
else:
    print("Você errou!", numero_secreto)
    