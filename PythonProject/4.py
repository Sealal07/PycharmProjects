class Dish: #блюдо
    def __init__(self, name, price, calories):
        self.name = name
        self.price = price
        self.calories = calories

    def __str__(self):
        return f'{self.name} - {self.price} ({self.calories} ccl.)'

dish = Dish("Tomatoes", 70, 5)
print(dish)

class Dessert(Dish):
    def __init__(self, name, price, calories, issugarfree=False):
        super().__init__(name, price, calories)
        self.issugarfree = issugarfree

    def __str__(self):
        return super().__str__() + f' {'без сахара' if self.issugarfree else ''}'

# cheesecake = Dessert('Cheesecake', 500, 300)
# print(cheesecake)
# ice_cream = Dessert('Ice Cream', 300, 150, True)
# print(ice_cream)

# Полиморфизм - способность объекта вести себя по разному
# в зависимости от класса от которого его вызывают

n = 5
s = 'abc'
l = [1, 2, 3]
def func():
    pass
class Test:
    pass

# print(type(n))
# print(type(s))
# print(type(l))
# print(type(func))
# print(type(Test))
# print(type(dish))

# 5 + 7 - * / > < >= <= == !=

# Перегрузка оператора

class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

# v1 + v2 = v3  self-v1    other-v2
    def __add__(self, other): # +
        return Vector(self.x+other.x, self.y+other.y)
    def __str__(self):
        return f'{self.x} {self.y}'

# v1 = Vector(5, 9)
# v2 = Vector(3, 5)
# v3 = v1 + v2  # v1.__add__(v2)
# print(v3)

class Number:
    def __init__(self, num):
        self.num = num

    def __sub__(self, value): # -
        return self.num * value

    def __str__(self):
        return self.num

# n = Number(6)
# res = n - 5
# print(res)
# res2 = 7 - 2
# print(res2)

class Human:
    pass

class Duck:
    def kra_kra(self):
        return 'kra'


def duck_typing(obj):
    obj.kra_kra()

