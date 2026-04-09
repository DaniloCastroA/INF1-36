# Em um projeto de agricultura de precisão, uma fazenda está testando o uso de drones para lançar sensores
# de umidade do solo sobre talhões experimentais quadrados de 1 hectare (lado de 100 m). O mecanismo de
# lançamento possui controles e dispositivos que garantem que os sensores pousarão dentro do talhão—ou
# seja, a posição de pouso é aleatória dentro do talhão, mas não fora dele. A imprecisão remanescente (vento,
# turbulência) justifica modelar cada posição como aproximadamente uniforme dentro do talhão e
# independente entre sensores.
# Considere que os pontos 𝐴(𝑥1, 𝑦1), 𝐵(𝑥2, 𝑦2) e 𝐶(𝑥3, 𝑦3) representam as posições onde três sensores
# caíram, a área do triângulo formado por eles pode ser obtida pela expressão:
# Á𝑟𝑒𝑎 =(1/2)|𝑥1(𝑦2 − 𝑦3) + 𝑥2(𝑦3 − 𝑦1) + 𝑥3 (𝑦1 − 𝑦2)|
# Considere também que, quanto maior a área de
# cobertura formada pelos três sensores, melhor é o
# nível de cobertura espacial, cuja qualidade está
# refletida na tabela ao lado em 4 categorias.
# Com base no que foi exposto, estime por simulação,
# usando o gerador de números aleatórios padrão do R ou
# Python e semente 123, a probabilidade de ocorrência
# de cada categoria de qualidade de cobertura (Ruim,
# Média, Boa, Excelente).
import random
random.seed(123)
def calculaAreaTriangulo():
    ladoQuadrado=100
    areaQuadrado=ladoQuadrado*ladoQuadrado
    sensorA={}
    sensorB={}
    sensorC={}
    lista=[sensorA,sensorB,sensorC]
    for sensor in lista:
        x=random.uniform(0,100)
        y=random.uniform(0,100)
        sensor["x"]=x
        sensor["y"]=y
    x1=sensorA["x"]
    y1=sensorA["y"]
    x2=sensorB["x"]
    y2=sensorB["y"]
    x3=sensorC["x"]
    y3=sensorC["y"]
    absoluto=abs(x1*(y2-y3)+x2*(y3-y1)+x3*(y1-y2))
    area =(1/2)* absoluto

    x=area/areaQuadrado
    resultado={"ruim":0,"media":0,"boa":0,"excelente":0}
    if(x<0.05):
        resultado["ruim"]+=1
    elif(x<0.10):
        resultado["media"]+=1
    elif(x<0.20):
        resultado["boa"]+=1
    else:
        resultado["excelente"]+=1
    return resultado

resultado={}
ruim=0
media=0
boa=0
excelente=0
for n in range(1000):
    resultado = calculaAreaTriangulo()
    ruim+=resultado["ruim"]
    media+=resultado["media"]
    boa+=resultado["boa"]
    excelente+=resultado["excelente"]
print("chances ruins: ",ruim/1000,"chances media: ",media/1000,"chances boa: ",boa/1000,"chances excelente: ",excelente/1000)

    