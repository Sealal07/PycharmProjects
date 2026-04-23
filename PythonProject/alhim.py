class Potion:
    def __init__(self, name, mana):
        self.name = name
        self.__mana = mana

    @property
    def mana(self):
        return self.__mana

    @mana.setter
    def mana(self, value):
        if value > 0:
            self.__mana = value
        else:
            self.__mana = 0

    def __add__(self, other):
        return Potion(f'{self.name}&{other.name}', self.mana + other.mana)

    def __sub__(self, other):
        if self.mana - other.mana < 0:
            return Potion(self.name, 0)

        return Potion(self.name, self.mana - other.mana)

    def __eq__(self, other): # ==
        if self.mana == other.mana:
            return 'Маны равны'
        else:
            return 'Маны не равны'

    def __gt__(self, other): #>
        if self.mana > other.mana:
            return f'{self} имеет больше маны чем {other}'
        else:
            return f'{self} имеет меньше маны чем {other}'

    def __str__(self):
        return f'Зелье {self.name}: {self.mana} маны'

potion1 = Potion('Health', 100)
potion2 = Potion('Mana', 75)

potion1.mana = -40
print(potion1)
print(potion1 + potion2)
print(potion2 - potion1)

print(potion1 == potion2)
print(potion1 > potion2)

460027


