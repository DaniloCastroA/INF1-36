import random
random.seed(123)
def pacman():
    pacman={"x":1, "y":1}
    fantasma1={"x":11,"y":11}
    fantasma2={"x":1, "y":11}
    fantasma3={"x":11,"y":1}
    listaFantasma=[fantasma1,fantasma2,fantasma3]
    fruta1={}
    fruta2={}
    fruta3={}
    fruta4={}
    fruta=4
    listaFruta=[fruta1,fruta2,fruta3,fruta4]
    posicoes=[1,2,3,4,5,6,7,8,9,10,11]
    listaPosicoesX=[2,3,4,5,6,7,8,9,10,11]
    listaPosicoesY=[2,3,4,5,6,7,8,9,10,11]

    perdeu=False

    for frutas in listaFruta:

        frutas["x"]=random.choice(listaPosicoesX)
        listaPosicoesX.remove(frutas["x"])
        frutas["y"]=random.choice(listaPosicoesY)
        listaPosicoesY.remove(frutas["y"])

    while(fruta>0 and perdeu==False):
        pacman=andar(pacman)
        for frutas in listaFruta[:]:
            if(pacman["x"]==frutas["x"] and pacman["y"]==frutas["y"]):
                listaFruta.remove(frutas)
                fruta-=1
        if(fruta==0):
            return 1
        for fantasma in listaFantasma:
            fantasma=andar(fantasma)
            if(fantasma["x"]==pacman["x"] and fantasma["y"]==pacman["y"]):
                
                perdeu=True
    if(perdeu):
        return 0
    elif(fruta==0):
        return 1

def andar(personagem):
    xOuY=random.choices([1,-1],[0.50,0.50])[0]
    if(xOuY>0):
        andarOuVoltar=random.choices([1,-1],[0.50,0.50])[0]
        if((personagem["x"]+andarOuVoltar)<1):
            personagem["x"]+=(andarOuVoltar*-1)
        elif((personagem["x"]+andarOuVoltar)>11):
            personagem["x"]+=(andarOuVoltar*-1)
        else:
            personagem["x"]+=(andarOuVoltar)
    else:
        subirOuDescer=random.choices([1,-1],[0.50,0.50])[0]
        if((personagem["y"]+subirOuDescer)<1):
            personagem["y"]+=(subirOuDescer*-1)
        elif((personagem["y"]+subirOuDescer)>11):
            personagem["y"]+=(subirOuDescer*-1)
        else:
            personagem["y"]+=(subirOuDescer)
    return personagem
vitorias=0
for n in range(1000):
    vitorias+=pacman()
print("chances de vitoria do pacman:",vitorias/1000)