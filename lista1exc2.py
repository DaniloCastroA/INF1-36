
import random
random.seed(123)
def calculaVida():
    substituicao=0
    numFalhaTot=0
    vidaUtil=1
    custo=0
    leve=[0.01,400]
    moderado=[0.03,500]
    severo=[0.07,700]
    loop=720*1000
    while(loop>0):
        falhaTotal=random.random()
        if(falhaTotal<=0.002):
            substituicao+=1
            numFalhaTot+=1
            custo+=2000
            vidaUtil=1
        escolha=random.choices([leve,moderado,severo], weights=[70,20,10])[0]
        if(vidaUtil<=0):
            custo+=escolha[1]
            substituicao+=1
            vidaUtil=1
        else:
            vidaUtil=vidaUtil-escolha[0]
        loop-=1

    return (substituicao,custo,numFalhaTot)

substituicao=0
custo=0
numFalhaTot=0

substituicao,custo,numFalhaTot=calculaVida()

print("media de substituicoes: ",substituicao/1000)
print("O custo médio total por simulação: ", custo/1000)
print("O número médio de falhas totais aleatórias: ",numFalhaTot/1000)