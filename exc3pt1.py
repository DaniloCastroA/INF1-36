# 1) Uma empresa de software realizou a contagem não ajustada de 3500 pontos de função para um sistema a ser
# desenvolvido. Como parte do processo de Análise de Pontos de Função (APF), o valor deve ser ajustado conforme as
# 14 características gerais do sistema, que recebem notas de 0 a 5.
# O Fator de Ajuste (FA) é dado por:
# 𝐹𝐴 = 0.65 + 0.01 × 𝑆𝑜𝑚𝑎 𝑑𝑎𝑠 14 𝑐𝑎𝑟𝑎𝑐𝑡𝑒𝑟í𝑠𝑡𝑖𝑐𝑎𝑠
# e o total de Pontos de Função (PF) ajustado é dado por:
# 𝑃𝐹𝑎𝑗𝑢𝑠𝑡𝑎𝑑𝑜 = 𝑃𝐹𝑛ã𝑜−𝑎𝑗𝑢𝑠𝑡𝑎𝑑𝑜 × 𝐹𝐴
# As características do sistema não são conhecidas com certeza e, por isso, foram atribuídas probabilidades fixas para
# cada uma delas:
# • Distribuição de dados: 2 (20%), 3 (60%), 4 (20%)
# • Requisitos de desempenho: 3 (10%), 4 (70%), 5 (20%)
# • Reusabilidade: 1 (10%), 2 (70%), 3 (20%)
# • Complexidade de processamento: 2 (10%), 3 (60%), 4 (20%), 5 (10%)
# • Outras 10 características: 1 (20%), 2 (60%), 3 (20%)
# Além disso, há incerteza nos parâmetros de produtividade e custo:
# • Produtividade (h/PF): 4h (20%), 5h (70%), 6h (10%)
# • Custo por hora (R$): 80 (20%), 100 (60%), 120 (20%)



import random
random.seed(123)
aux=0
nsamples = 10000

soma_pf_ajustado=0


for simulacao in range(nsamples):

    # Distribuição de dados: 2 (20%), 3 (60%), 4 (20%)
    distribuicao_dados=random.choices([2,3,4],weights=[0.2,0.6,0.2])[0]
    # • Requisitos de desempenho: 3 (10%), 4 (70%), 5 (20%)
    req_desempenho=random.choices([3,4,5],weights=[0.1,0.7,0.2])[0]
    # • Reusabilidade: 1 (10%), 2 (70%), 3 (20%)
    reusabilidade=random.choices([1,2,3],weights=[0.1,0.7,0.2])[0]
    # • Complexidade de processamento: 2 (10%), 3 (60%), 4 (20%), 5 (10%)
    complex_process=random.choices([2,3,4,5],weights=[0.1,0.6,0.2,0.1])[0]
    # • Outras 10 características: 1 (20%), 2 (60%), 3 (20%)

    n=10
    soma_outras=0
    while(n>0):
        outras=random.choices([1,2,3],weights=[0.2,0.6,0.2])[0]
        soma_outras+=outras
        n=n-1
    # • Produtividade (h/PF): 4h (20%), 5h (70%), 6h (10%)
    produtividade = random.choices([4,5,6], weights=[0.20,0.70,0.10])[0]

    # • Custo por hora (R$): 80 (20%), 100 (60%), 120 (20%)
    custo_p_hora=random.choices([80,100,120],weights=[0.2,0.6,0.2])[0]


    soma14=soma_outras+complex_process+reusabilidade+req_desempenho+distribuicao_dados
    fa = 0.65 + 0.01 * soma14
    pf_ajustado = 3500 * fa
    soma_pf_ajustado+=pf_ajustado
    hora=pf_ajustado*produtividade
    aux+=produtividade
    print(aux)
    semana=hora/40
    

soma_pf_ajustado=soma_pf_ajustado/10000
# Com base no que foi exposto e usando simulação (10.000 execuções), pede-se:
# a) O valor médio esperado de 𝑃𝐹𝑎𝑗𝑢𝑠𝑡𝑎𝑑𝑜.
print("valor medio PFajustado:",soma_pf_ajustado)

# b) O tempo médio em semanas (40h/semana) para o desenvolvimento.
print(semana)
