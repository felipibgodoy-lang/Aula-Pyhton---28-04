# minhalista = ['café', 'água', 'açucar']
#
# print(f'primeiro elemento: {minhalista[0]}')
# print(f'tamanho da lista: {len(minhalista)}')
# print(f'ultimo elemento: {minhalista[len(minhalista)-1]}')
# #
# # como acrescentar itens numa lista?
# # O metodo append faz isso e acrescenta no FINAL
#
# print('\n')
# print(minhalista)
# minhalista.append('chantily')
# minhalista.append('chá')
# print(minhalista)
#
# # E para remover itens na lista?
# # usamos o metodo pop
# # ele sem parametro remove o fim da lista
# minhalista.pop(1)
# print(minhalista)
# print('\n')
#
#
# TODO ELEMENTO ITERÁVEL podemos percorrer através do FOR
# print('Elementos um a um')
# for item in minhalista:
#     print(item)
# print('\n')
#
# # percorrendo a lista pelos ÍNDICES da lista
#
# for i in range (len(minhalista)):
#     print(minhalista[i])

# lista vazia
# cadastrar com while true / break
numeros = []

while True:
    n = int(input('Entre com um número ou zero para sair: '))
    if n == 0:
        break
    numeros.append(n)
print(numeros)
# imprimir a colecao com os elemenso lado a lado

for item in numeros:
    print(item, end=',')






