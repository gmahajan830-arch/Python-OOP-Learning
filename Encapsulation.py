"""
Encapsulation: It binds data & method together
Access modifier=> public=> access everywhere
protected=> accessible to own/inherited class
Private=> not accessible outside the class 
"""
#===========================
'''In simple words, encapsulation means binding data and methods together and protecting data from direct modification.
Purpose of Encapsulation
1. Data protection.
2. Prevent unauthorized modification.
3. Provide controlled access to data.
4. Improve code security and maintainability.

2. Types of access modifiers in Python
Python has three access conventions:

Access      modifier     	Syntax	Description
Public	      name	     Accessible from anywhere
Protected	 _name	     Intended for class and subclass use
Private  	__name	     Uses name mangling to restrict direct access'''

"""Encapsulation is one of the four pillars of Object-Oriented Programming. It is the process of wrapping data and methods
 into a single unit called a class. It also restricts direct access to data using public, protected and private naming conventions.
  We can provide controlled access to private data using getter and setter methods."""

#Consider a bank account.

#A customer should not directly modify their bank balance. Instead, they should deposit or withdraw money through methods
class Bank:

    def __init__(self, balance):
        self.__balance = balance

    def deposit(self, amount):
        self.__balance += amount
        print("Deposited:", amount)

    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            print("Withdrawn:", amount)
        else:
            print("Insufficient balance")

    def get_balance(self):
        return self.__balance


b1 = Bank(10000)

b1.deposit(5000)
b1.withdraw(2000)

print("Available balance:", b1.get_balance())
#====================================================================
print("===============================================")
class employee:
    def __init__(self,salary):
        self.__salary = salary #private variable=> __variablename

    def __update_salary(self,salary1):
        if salary1>0:
            self.__salary = salary1

        else:
            print("Invalid salary")
    def display_salary(self):
        print("Salary: ",self.__salary+1000)
    def detials(self):
        return self.__update_salary(-7000)
e1 = employee(60000)
e1.display_salary()
#print(e1.__salary) we can't acces it dicectly
e2 = employee(-90000)
e1.detials()
#e1.__update_salary(-7000)
"""
private variables: __variablename
private method: __methodname()
protected variables: _variable_name
protected method: _method_name()
"""
print("====================================================")
x=2 #global variable public  variable we can print it
def add():
    y=2 #local variable (private) we can print it
    print(x+y)
s1=add()
print(s1)
# print(y)          ^
# NameError: name 'y' is not defined
print(x)