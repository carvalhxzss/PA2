################################################################
# Descrição: Ler 25 temperaturas em Celsius (matriz A), 
#            converter para Fahrenheit (matriz B) e apresentar ambas.
# Parâmetros de entrada: 25 valores reais (temperaturas Celsius)
# Valores de saída: Elementos das matrizes A e B
# Autor:                 Yago Luan Carvalho
################################################################

A = []
B = []

print("Digite 25 temperaturas em Celsius:")
for i in range(25):
    temp = float(input(f"Temperatura {i+1}: "))
    A.append(temp)
    B.append(temp * 9/5 + 32)

print("\nMatriz A (Celsius):")
for i in range(25):
    print(f"A[{i}] = {A[i]}")

print("\nMatriz B (Fahrenheit):")
for i in range(25):
    print(f"B[{i}] = {B[i]}")
