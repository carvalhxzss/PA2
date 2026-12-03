################################################################
# Descrição: Ler duas matrizes A e B com 10 inteiros cada. 
#            Matriz C = soma dos quadrados dos elementos correspondentes.
#            Apresentar C em ordem decrescente.
# Parâmetros de entrada: 20 valores inteiros (10 para A e 10 para B)
# Valores de saída: Elementos da matriz C em ordem decrescente
# Autor:                 Yago Luan Carvalho
################################################################

A = []
B = []
C = []

print("Digite 10 números inteiros para a matriz A:")
for i in range(10):
    A.append(int(input(f"A[{i+1}]: ")))

print("Digite 10 números inteiros para a matriz B:")
for i in range(10):
    B.append(int(input(f"B[{i+1}]: ")))

for i in range(10):
    C.append(A[i]**2 + B[i]**2)

C.sort(reverse=True)

print("\nMatriz C (soma dos quadrados em ordem decrescente):")
for i in range(10):
    print(f"C[{i}] = {C[i]}")
