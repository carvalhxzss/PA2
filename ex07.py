################################################################
# Descrição: Ler A e B com 15 inteiros cada. C = elementos de A,
#            D = fatorial de B. E = (C - D) + (A + B).
#            Apresentar E em ordem crescente.
# Parâmetros de entrada: 30 valores inteiros (15 para A e 15 para B)
# Valores de saída: Elementos da matriz E em ordem crescente
# Autor:                 Yago Luan Carvalho
################################################################

import math

A = []
B = []
C = []
D = []
E = []

print("Digite 15 números inteiros para a matriz A:")
for i in range(15):
    A.append(int(input(f"A[{i+1}]: ")))

print("Digite 15 números inteiros para a matriz B:")
for i in range(15):
    B.append(int(input(f"B[{i+1}]: ")))

for i in range(15):
    C.append(A[i])  # somatório do elemento = o próprio valor
    D.append(math.factorial(B[i]))
    E.append((C[i] - D[i]) + (A[i] + B[i]))

E.sort()

print("\nMatriz E (em ordem crescente):")
for i in range(15):
    print(f"E[{i}] = {E[i]}")
