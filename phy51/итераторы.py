# numbers = [1, 2, 3]
# iterator = iter(numbers)
# while True:
#     try:
#         print(next(iterator)) # 1
#     except StopIteration:
#         break
#     # print(next(iterator)) # 2
#     # print(next(iterator)) # 3
# # print(next(iterator))
#
# for n in numbers:
#     print(n)
#
# # 'hello'
# # {1, 2, 3}
# # (4, 5, 6)
# # iter()
# # next()
# with open('f.txt', 'r') as file:
#     iterator = iter(file)
#     for _ in range(10):
#         print(next(iterator).strip())

# 1
orders = ['кофе', 'чай', 'пирожное', 'сэндвич']
order_iter = iter(orders)
while True:
    try:
        order = next(order_iter)
        print(f'обрабатывается заказ {order}')
    except StopIteration:
        print('все заказы обработаны')
        break










