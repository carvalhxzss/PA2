################################################################
# Descrição: Ler matriz A com 6 elementos reais. Construir B 
#            onde posições ímpares de B recebem pares de A e 
#            posições pares de B recebem ímpares de A.
# Parâmetros de entrada: 6 valores reais
# Valores de saída: Elementos das matrizes A e B
# Autor:                 Yago Luan Carvalho
################################################################

A = []
B = [0] * 6

print("Digite 6 números reais para a matriz A:")
for i in range(6):
    A.append(float(input(f"A[{i+1}]: ")))

# B[par] = A[ímpar], B[ímpar] = A[par]
for i in range(6):
    if i % 2 == 0:  # índice par em B
        B[i] = A[i + 1]
    else:  # índice ímpar em B
        B[i] = A[i - 1]

print("\nMatriz A:")
for i in range(6):
    print(f"A[{i}] = {A[i]}")

print("\nMatriz B:")
for i in range(6):
    print(f"B[{i}] = {B[i]}")
