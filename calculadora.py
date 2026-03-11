#calculadora de Aprovação Escolar

nome = input("Digite o nome do estudante: ")

soma_notas = 0 
quantidade_trimestre = 3 
meta_aprovação = 180 

#Coleta as notas dos 3 períodos 
for i in range(1, quantidade_trimestre + 1):
    nota = float (input("Informe a nota{i}º período: "))
    soma_notas +=nota 

print("-" * 30)
print(f"Estudante: {nome}")
print(f"Pontuação Total: {soma_notas}")

#verifica o Status do aprovação 
if soma_notas >= meta_aprovação:
    print("Status: APROVADÃO! parabens!! Finalmente!!")
    else:
        pontos_faltantes =
        meta_aprovação - soma_notas
        print("Status: TENTE OUTRA VEZ!")
        print(f" Faltaram {pontos_faltantes} pontos para atingir o mínimo de {meta_aprovação}.")