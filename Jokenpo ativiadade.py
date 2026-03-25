#Jogo JokenPo
import random

opcoes = ["Pedra", "Papel", "Tesoura"]

jogador = str(input("Escolha entre Pedra, Papel ou tesoura:").capitalize())

pc = random.choice(opcoes)

if(jogador == pc):
    print("Empate!")
    
elif(jogador == "Pedra" and pc == "Papel"):
    print("Você perdeu :(")
    
elif(jogador == "Pedra" and pc == "Tesoura"):
    print("Você ganhou :)")
    
elif(jogador == "Tesoura" and pc == "Papel"):
    print("Você ganhou :)")
    
elif(jogador == "Tesoura" and pc == "Pedra"):
    print("Você perdeu :(")
    
elif(jogador == "Papel" and pc == "Tesoura"):
    print("Você perdeu :(")
    
elif(jogador == "Papel" and pc == "Pedra"):
    print("Você ganhou :)")
    
else:
    ("Opção inválida")



    
    