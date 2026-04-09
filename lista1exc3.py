# Em um campeonato, três lutadores (A, B e C) participam de uma etapa de dupla eliminação em que os confrontos
# são disputados em formato de duelos individuais. No primeiro duelo, dois lutadores se enfrentam, enquanto o terceiro
# aguarda (descansa). O vencedor do primeiro duelo permanece para o próximo duelo, enfrentando o lutador que ficou
# aguardando; o perdedor do primeiro duelo é eliminado da etapa; o vencedor do segundo duelo é o campeão da etapa.
# As probabilidades de vitória entre os lutadores em duelos diretos são: A vence B com probabilidade 0,60; B vence C
# com probabilidade 0,65; C vence A com probabilidade 0,55. O lutador A, por ter apresentado melhor desempenho que
# os lutadores B e C em etapas anteriores do campeonato, apresenta probabilidade de 0,4 de ser escolhido para
# descansar no primeiro duelo enquanto os lutadores B e C apresentam a mesma probabilidade. Assumindo que os
# resultados dos duelos são independentes e que o lutador que aguarda no primeiro duelo é escolhido aleatoriamente,
# utilize simulação (1.000 execuções e semente 123) para estimar a probabilidade de cada lutador vencer a etapa.

import random
random.seed(123)
def calculaGanhador():
    lutadorA={"B":60, "C":45, "vitoria":0}
    lutadorB={"A":40,"C":65, "vitoria":0}
    lutadorC={"B":35,"A":55, "vitoria":0}

    descansar=random.choices([lutadorA,lutadorB,lutadorC],weights=[40,30,30])[0]
    if(descansar==lutadorA):
        luta=random.choices([lutadorB,lutadorC], weights=[lutadorB["C"],lutadorC["B"]])[0]
        if(luta==lutadorB):
            luta=random.choices([lutadorB,lutadorA], weights=[lutadorB["A"],lutadorA["B"]])[0]
            if(luta==lutadorA):
                lutadorA["vitoria"]+=1
            else:
                lutadorB["vitoria"]+=1
        else:
            luta=random.choices([lutadorA,lutadorC], weights=[lutadorA["C"],lutadorC["A"]])[0]
            if(luta==lutadorA):
                lutadorA["vitoria"]+=1
            else:
                lutadorC["vitoria"]+=1
    
    if(descansar==lutadorB):
        luta=random.choices([lutadorA,lutadorC], weights=[lutadorA["C"],lutadorC["A"]])[0]
        if(luta==lutadorA):
            luta=random.choices([lutadorB,lutadorA], weights=[lutadorB["A"],lutadorA["B"]])[0]
            if(luta==lutadorA):
                lutadorA["vitoria"]+=1
            else:
                lutadorB["vitoria"]+=1
        else:
            luta=random.choices([lutadorC,lutadorB], weights=[lutadorC["B"],lutadorB["C"]])[0]
            if(luta==lutadorC):
                lutadorC["vitoria"]+=1
            else:
                lutadorB["vitoria"]+=1

    if(descansar==lutadorC):
        luta=random.choices([lutadorA,lutadorB], weights=[lutadorA["B"],lutadorB["A"]])[0]
        if(luta==lutadorA):
            luta=random.choices([lutadorC,lutadorA], weights=[lutadorC["A"],lutadorA["C"]])[0]
            if(luta==lutadorA):
                lutadorA["vitoria"]+=1
            else:
                lutadorC["vitoria"]+=1
        else:
            luta=random.choices([lutadorC,lutadorB], weights=[lutadorC["B"],lutadorB["C"]])[0]
            if(luta==lutadorC):
                lutadorC["vitoria"]+=1
            else:
                lutadorB["vitoria"]+=1


    return (lutadorA,lutadorB,lutadorC)


lutadorA={}
lutadorAV=0
lutadorB={}
lutadorBV=0
lutadorC={}
lutadorCV=0
n=1000
while(n>0):
    lutadorA,lutadorB,lutadorC=calculaGanhador()
    lutadorAV+=lutadorA["vitoria"]
    lutadorBV+=lutadorB["vitoria"]
    lutadorCV+=lutadorC["vitoria"]
    n-=1

print(lutadorAV/1000,lutadorBV/1000,lutadorCV/1000)
