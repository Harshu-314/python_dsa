#ENCAPSULATION
# class A:
#     def __init__ (self,name,age,gender):
#         self.__name=name#private
#         self._age=age#protected
#         self.gender=gender#publicvariable
#     def display(self):
#         print(self.__name)
#         print(self._age)
#         print(self.gender)
#     def setAge(self,age):
#         self._age=age
# a=A("sai",21,"male")
# a.display()
# a.setAge(22)
# a.display()


#abstraction
# from abc import ABC, abstractmethod
# class BankAccount(ABC):
#     def __init__ (self,balance):
#         self.__balance=balance
#     def deposit(self,amount):
#         self.__balance+=amount
#     def withdraw(self,amount):
#         self.__balance-=amount
#     def getBalance(self):
#         return self.__balance
#     @abstractmethod
#     def interestcalc(self):
#         pass
# class SavingAccount(BankAccount):
#     def interestcalc(self):
#         return self._BankAccount__balance * 0.05

#POLYMORPHISM
class Animal:
    print("Animal Sound")
class Dog(Animal):
    def sound(Self):
        print("woof")
class Cat(Animal):
    def sound(self):
        print("Meow")
        