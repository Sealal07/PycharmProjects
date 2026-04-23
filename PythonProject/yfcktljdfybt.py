# class Cat: #шаблон
#     def __init__(self, name, owner):
#         self.name = name  #свойства
#         self.owner = owner
#
#     def mew(self): # метод
#         return f'{self.name} говорит "МЯУ"'
#
# cat = Cat('Luna', 'Sasha') # объект
#
#
# class Transport: # родительский класс
#     def __init__(self, color, age): # конструктор класса
#         self.color = color
#         self.age = age
#
#     def move(self):
#         return 'транспорт движется'
#
# class Car(Transport): # дочерний класс
#     def __init__(self, color_p, age_p, speed, fuel):
#         super().__init__(color_p, age_p)
#         self.speed = speed
#         self.fuel = fuel
#
#     def move(self):# переопределение метода
#         return f'Car move with speed {self.speed}'
#
#
# car = Car('red', 40, 150, 95)
# print(car.color)
# print(car.speed)
# print(car.move())
# print(Car.__dict__) # атрибуты класса
# print(car)

class Employee:
    def __init__(self, name, employee_id, base_salary):
        self.name = name
        self.employee_id = employee_id
        self.base_salary = base_salary

    def get_salary(self):
        return self.base_salary

    def get_info(self):
        return f'Name: {self.name}, ID: {self.employee_id}'

class Manager(Employee):
    def __init__(self, name, employee_id, base_salary, bonus):
        super().__init__(name, employee_id, base_salary)
        self.bonus = bonus

    def get_salary(self):
        return self.base_salary + self.bonus

class Developer(Employee):
    def __init__(self, name, employee_id, base_salary, programming_language):
        super().__init__(name, employee_id, base_salary)
        self.programming_language = programming_language
    def get_salary(self):
        return self.base_salary * 1.10

class Intern(Employee):
    def __init__(self, name, employee_id, base_salary, university):
        super().__init__(name, employee_id, base_salary)
        self.university = university
    def get_salary(self):
        return max(self.base_salary, 1000)

manager = Manager('Ivan', 1,
                  40000, 20000)
print(manager.get_salary())


