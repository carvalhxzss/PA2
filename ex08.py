################################################################
# Descrição: Ler matriz A com 10 inteiros. Construir matriz C 
#            (10x3): col1 = A+5, col2 = fatorial(A), col3 = A².
#            Apresentar a matriz C.
# Parâmetros de entrada: 10 valores inteiros
# Valores de saída: Elementos da matriz C (duas dimensões)
# Autor:                 Yago Luan Carvalho
################################################################

import math

A = []
C = []

print("Digite 10 números inteiros para a matriz A:")
for i in range(10):
    A.append(int(input(f"A[{i+1}]: ")))

for i in range(10):
    linha = [
        A[i] + 5,
        math.factorial(A[i]),
        A[i] ** 2
    ]
    C.append(linha)

print("\nMatriz C (3 colunas):")
print("   A+5   |  Fatorial  |  Quadrado")
print("-" * 40)
for i in range(10):
    print(f"C[{i}]: {C[i][0]:6} | {C[i][1]:10} | {C[i][2]:8}")
