# class Person:
    
#     def init(self, name , age):
#         self.name = name

#     def greet(self):
#         return f"Привет, меня зовут {self.name}"

# p = Person("Aijana", 25)    
# print(p.greet())




# class Cat:

#     species = "Felis cat" # атрибут класса - общий для всех

#     def init(self, name):
#         self.name  = name  # атрибут экземпляра - уникален


# name - публичный

# _name - защищенный (по соглашению: не трогать извне)

# name - имя 'Заперто' (name mangling): превращается в я(( _ClassName__name )), усложняя доступ извне


# class Account:
#     def __init(self, balance):
#         self._balance = balance #защищенный
#         self.pin = 1234       # приватный  (name mangling)

# a = Account(1000)
# print(a._balance)

# print(a._Account__pin)





# class MyClass:

#     count  = 0

#     def __init(self):
#         MyClass.count += 1

#     @classmethod
#     def get_count(cls):
#         return cls.count

#     @staticmethod
#     def util(x, y):
#         return x + y



# class Restangle:

#     def init(self, w, h):
#         self._w = w
#         self._h = h

    
#     @property
#     def area(self):
#         return self._w * self._h

#     @property
#     def w (self):
#         return self._w

#     @w.setter
#     def w (self, value):
#         if w(self, value):
#             if value <=0:
#                 raise ValueError("ширина > 0")    
#             self._w = value

# r = Restangle(3, 4)
# print(r.area)