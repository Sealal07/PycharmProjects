class ErrorTest(TypeError):
    '''Docstring test class'''
    pass

class Meta(type):
    def __new__(cls, name, bases, attrs):
        print(f'{cls.__doc__}')


class Dov(metaclass=Meta):
    '''fkfkfk'''
    pass

