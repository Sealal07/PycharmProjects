import math


class Airplane:
    def __init__(self, name, capacity):
        self.name = name
        self.capacity = capacity #вместимость
        self.passenger = 0  #кол-во человек на борту

    def __str__(self):
        return (f'{self.name} with capacity {self.capacity}.'
                f'Passenger number {self.passenger}.')

    def __add__(self, value):
# + добавление пассажиров на борт при вызове от объекта Airplane
        if isinstance(value, int):
            if value > 0:
                if value + self.passenger <= self.capacity:
                    self.passenger += value
                else:
                    self.passenger = self.capacity
            else:
                print('Должно быть > 0')
        else:
            print('Должно быть числом')

# - вычитание пассажиров (не может быть меньше нуля)
    def __sub__(self, value):
        if isinstance(value, int):
            if value > 0:
                if self.passenger - value >= 0:
                    self.passenger -= value
                else:
                    self.passenger = 0
            else:
                print('Должно быть > 0')
        else:
            print('Должно быть числом')

# airplane1 = Airplane('Boing', 343)
# airplane1 + 400
# print(airplane1)
# airplane1 - 200
# print(airplane1)
# airplane1 - 300
# print(airplane1)


# ИНКАПСУЛЯЦИЯ

# public  публичный
# protected защищенный
# private приватный

# class Test:
#     def __init__(self, atr1, atr2):
#         self.atr1 = atr1 #публичный
#         self._atr2 = atr2 #защищенный  _
#         self.__atr3 = 0 #приватный __
#
#     def get(self):
#         return self._atr2
#
#     def set(self, value):
#         self._atr2 = value
#
# test = Test(1, 2)
# print(test.atr1)
# print(test._atr2)
# print(test._Test__atr3)

import math

class Circle:
    def __init__(self, radius):
        self.radius = radius
        self._area = None

    @property  # геттер
    def area(self):
        return self._area

    @area.setter #сеттер
    def area(self, value):
        self._area = value


c = Circle(2)
value = math.pi * (c.radius ** 2)
c.area = value
print(c.area) #обращаемся как к свойству (переменной)