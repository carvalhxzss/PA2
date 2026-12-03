################################################################
# Descrição: Ler 30 números inteiros (matriz A) e apresentar 
#            a quantidade de valores pares e ímpares.
# Parâmetros de entrada: 30 valores inteiros
# Valores de saída: Quantidade de pares e ímpares
# Autor:                 Yago Luan Carvalho
################################################################

A = []
pares = 0
impares = 0

print("Digite 30 números inteiros:")
for i in range(30):
    num = int(input(f"Número {i+1}: "))
    A.append(num)
    if num % 2 == 0:
        pares += 1
    else:
        impares += 1

print(f"\nQuantidade de pares: {pares}")
print(f"Quantidade de ímpares: {impares}")
