#Atividade para entrega

salario = float(input("Digite seu salário:"))
tempo_de_servico = float(input("Digite o tempo de serviço:"))

#Reajuste%

if(salario <= 500):
    reajuste = salario * 0.25
    
elif(salario <= 1000):
    reajuste = salario * 0.20
    
elif(salario <= 1500):
    reajuste = salario * 0.15
    
elif(salario <= 2000):
    reajuste = salario * 0.10

else:
    reajuste = 0
    

#tempo de serviço 

if(tempo_de_servico <= 1):
    bonus = 0
    
elif(tempo_de_servico <= 1 and tempo_de_servico <= 3):
    bonus = 100
    
elif(tempo_de_servico <= 4 and tempo_de_servico <= 6):
    bonus = 200

    
elif(tempo_de_servico <= 7 and tempo_de_servico <= 10):
    bonus = 300


elif(tempo_de_servico > 10):
    bonus = 500
    
else:
    print("valores invalidos")
    
    
#Salario final
    
print(salario + reajuste + bonus)

