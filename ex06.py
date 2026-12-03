################################################################
# Descrição: Ler matriz A (10 strings) e B (15 strings). 
#            Matriz C = junção de A e B (25 elementos).
#            Apresentar C em ordem decrescente.
# Parâmetros de entrada: 25 strings (10 para A e 15 para B)
# Valores de saída: Elementos da matriz C em ordem decrescente
# Autor:                 Yago Luan Carvalho
################################################################

A = []
B = []

print("Digite 10 strings para a matriz A:")
for i in range(10):
    A.append(input(f"A[{i+1}]: "))

print("Digite 15 strings para a matriz B:")
for i in range(15):
    B.append(input(f"B[{i+1}]: "))

C = A + B
C.sort(reverse=True)

print("\nMatriz C (junção em ordem decrescente):")
for i in range(25):
    print(f"C[{i}] = {C[i]}")
