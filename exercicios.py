# i = 1
#
# par, impar = [], []
# while i<= 10:
#     n = int(input('Entre com o número inteiro'))
#
#     if n % 2 == 0:
#         par.append(n)
#     else:
#         impar.append(n)
#     i += 1

# for i in range (1,6+1,10):
#     print(i)

lista, par = [], []
#
# while True:
#     n = input('Digite um número: ')
#     for n in range (1,10+1):
#         print(n)
#     break
#
# numeros = []
#
# # Preenchendo a lista com 10 números
# for i in range(10):
#     while True:
#         try:
#             n = int(input(f'Digite o {i+1}º número: '))
#             numeros.append(n)
#             break
#         except ValueError:
#             print('Entrada inválida! Digite um número inteiro.')
#
# # a) Média aritmética
# media = sum(numeros) / len(numeros)
#
# # b) Soma dos números pares
# soma_pares = sum(n for n in numeros if n % 2 == 0)
#
# # Exibição dos resultados
# print('\nLista:', numeros)
# print(f'Média aritmética: {media:.2f}')
# print(f'Soma dos números pares: {soma_pares}')

# import random
#
# for i in range (20):
#     n = (random.randint (1,50), end = ' ')
#     print(n)

# import math
#
# for i in range (4):
#     n = float(input('Digite um número: '))
#     raiz = math.sqrt(n)
#     print(f'Raiz quadrada de {n} = [{raiz}')

#
# n = int(input('Digite um número inteiro: '))
#
# print(f'Divisores de {n}:')
#
# for i in range(1, n + 1):
#     if n % i == 0:
#         print(i)

import random

random.seed(42)  # define a "semente"
print(random.randint(1, 100))  # sempre vai gerar o mesmo número
print(random.randint(1, 100))  # sempre o mesmo segundo número