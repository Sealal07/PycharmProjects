# def generator():
#
#     yield 1
#     yield 2
#     yield 3
#
# gen = generator()
# print(next(gen))
# print(next(gen))
# print(next(gen))

# def count_up_to(limit):
#     count = 1
#     while count <= limit:
#         yield count
#         count += 1
# for n in count_up_to(5):
#     print(n)

# import sys
#
# num_list = [x**2 for x in range(1000)] # списковое включение
# num_gen = (x**2 for x in range(1000)) # генераторное выражение
#
# print(f'размер списка: {sys.getsizeof(num_list)} байт ')
# print(f'размер генератора: {sys.getsizeof(num_gen)} байт ')
# 8856
# 200
#
# sq_dict = {x: x**2 for x in range(5)}
# sq_set = {x**2 for x in range(5)}

# def read_file(filename):
#     with open(filename, 'r') as file:
#         for line in file:
#             yield line.strip()
#
# for line in read_file('log.txt'):
#     print(line)

# gen = (x for x in range(5))
# # res = list(gen)
# print(sum(gen)) #
# print(sum(gen)) #

# 3
def multiples(limit, divisor):
    for n in range(1, limit+1):
        if n % divisor == 0:
            yield n
limit = int(input('верхний предел: '))
divisor = int(input('делитель: '))
for m in multiples(limit, divisor):
    print(m)