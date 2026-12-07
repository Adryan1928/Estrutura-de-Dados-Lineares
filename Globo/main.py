import time


def calc_next_number(n):
    if n % 2 == 0:
        n = n // 2
    else:
        n = 3 * n + 1

    return n


def iterative_solution(nums):
    highest_count = 0
    highest_num = 0

    for n in nums:
        original_n = n
        count = 1
        while n != 1:
            n = calc_next_number(n)
            count += 1

        if count > highest_count:
            highest_count = count
            highest_num = original_n

    print(f"The number with the most items in the sequence is {highest_num} with {highest_count} items.")


def hashmap_solution(nums):
    hashmap = {}
    highest_num = 0

    for n in nums:
        count = 1
        original_n = n

        while n != 1:
            if n in hashmap:
                count += hashmap[n] - 1
                break
            n = calc_next_number(n)
            count += 1

        hashmap[original_n] = count

        if count > hashmap.get(highest_num, 0):
            highest_num = original_n

    print(f"The number with the most items in the sequence is {highest_num} with {hashmap[highest_num]} items.")

def main():
    """"
    Realizar a solução desse problema de forma iterativa, recursiva e com hashmap
    •A seguinte sequência iterativa é definida pelo conjunto de inteiros positivos onde:
    • n = n/2 (se n é par)
    • n = 3n + 1 (se n é ímpar)

    Por exemplo, usando as regras acima e começando pelo número 13, nós geraríamos a
    seguinte sequência:13 40 20 10 5 16 8 4 2 1, O que pode ser observado dessa sequência
    (começando no 13 e terminando no 1) é que ela contém 10 itens.

    Embora ainda não esteja matematicamente provado, é esperando que, dado um número
    inteiro positivo qualquer, a sequência sempre chegará em 1.

    Pergunta: Qual inteiro positivo abaixo de 1 milhão produz a sequência com mais itens?

    Desafio: Crie um código na linguagem de sua preferência que calcule a resposta. Não é
    necessário codificar no editor online. Você pode usar o ambiente de sua escolha e colar a
    resposta no editor. Vamos avaliar a correção da solução, performance e legibilidade do
    código.
    """

    nums = range(1, 1000000)

    time_start = time.time()
    iterative_solution(nums)
    time_end = time.time()
    print(f"Iterative solution took {time_end - time_start:.2f} seconds")

    time_start = time.time()
    hashmap_solution(nums)
    time_end = time.time()
    print(f"Hashmap solution took {time_end - time_start:.2f} seconds")


main()
