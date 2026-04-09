import random
def calculaPassos():
    estado1=0
    estado2=1
    estado3=2
    sistema={"estado1":0,"estado2":1,"estado3":0}
    escolha=estado2
    for n in range(999):
        if(escolha==estado1):
            escolha=random.choices([estado1,estado2,estado3], weights=[0.6,0.3,0.1])[0]
        elif(escolha==estado2):
            escolha=random.choices([estado1,estado2,estado3], weights=[0.2,0.5,0.3])[0]
        elif(escolha==estado3):
            escolha=random.choices([estado1,estado2,estado3], weights=[0.1,0.3,0.6])[0]


        if(escolha==estado1):
            sistema["estado1"]+=1
        elif(escolha==estado2):
            sistema["estado2"]+=1
        elif(escolha==estado3):
            sistema["estado3"]+=1

    return sistema
sistema=calculaPassos()
print("chance do estado 1: ", sistema["estado1"]/1000,"chance do estado 2: ", sistema["estado2"]/1000,"chance do estado 3: ", sistema["estado3"]/1000)