################################################################
# Descrição: Ler 15 números inteiros (matriz A), calcular o 
#            fatorial de cada (matriz B) e apresentar B em ordem crescente.
# Parâmetros de entrada: 15 valores inteiros
# Valores de saída: Elementos da matriz B ordenados de forma crescente
# Autor:                 Yago Luan Carvalho
################################################################

import math

A = []
B = []

print("Digite 15 números inteiros:")
for i in range(15):
    num = int(input(f"Número {i+1}: "))
    A.append(num)
    B.append(math.factorial(num))

B.sort()

print("\nMatriz B (fatoriais em ordem crescente):")
for i in range(15):
    print(f"B[{i}] = {B[i]}")
