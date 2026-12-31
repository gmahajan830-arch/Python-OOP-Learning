#nheritance in Python
# 1. What is Inheritance in Python?
# Inheritance is an OOP concept in which one class can acquire the properties (attributes) and methods of another class.
# In simple words:
# Inheritance allows us to reuse the code of an existing class without writing it again.
# Real-life example:
# - Parent class: Animal
# - Child class: Dog
# - Animal can eat.
# - Dog can eat and bark.
#================================================================
#Ex:1 single level inheritence :One child class inherits from one parent class.
class Father: #parent class

    def house(self):
        print("Father owns a house")

class Son(Father): #child class

    def bike(self):
        print("Son owns a bike")


s1 = Son()

s1.house()
s1.bike()
# Explanation
# 1. Father is the parent class.
# 2. Son is the child class.
# 3. Son(Father) means Son inherits from Father.
# 4. s1 = Son() creates an object of Son.
# 5. s1.house() calls the inherited parent method.
# 6. s1.bike() calls the child's own method.
# Important: The child class can access the parent's accessible methods and attributes.
#============================================================================================
#practicl implementation
#Ex:2 single level Example
class Account:
    def __init__(self,acc_no,holder_name):
        self.acc_no=acc_no
        self.holder_name=holder_name
    def deposit(self,amount):
        print(f"{self.holder_name} {amount} is deposited in your account")

class SavingAcount(Account):
    def __init__(self,acc_no,holder_name,interest_rate): #here the ,acc_no,holder_name is parent class atrributes(acount)
        super().__init__(acc_no,holder_name)#using super() key world we access the parent class atributes not need add self
        self.interest_rate=interest_rate #interest_rate is child class atributes we need add self
    def rate(self):
        print(f"{self.holder_name} interest rate on your loan is {self.interest_rate}")

#instance(object) is created for child class
c1=SavingAcount(4554,"ram",90)
c2=SavingAcount(3432,"baman",34)
print("single level inheritance")
print(c1.acc_no)
print(c1.holder_name)
print(c1.interest_rate)
c1.deposit(40000)
c1.rate()
#=========================================================================
#2. Multiple Inheritance
# One child class inherits from multiple parent classe
#class A is parent of class B & class C. Class B & C can access from A
class comapny:
    def __init__(self,comp_name,loc):
        self.comp_name = comp_name
        self.loc = loc
    def work_time(self):
        print(f"Office timing is 9:00 AM to 6:00 PM")
class Developer(comapny):
    def __init__(self, comp_name, loc,salary):
        super().__init__(comp_name, loc)
        self.salary = salary
    def Langauge(self):
        super().work_time()
        print(f"Developer is working on Python & earning salary {self.salary}RS.")
class Tester(comapny):
    def __init__(self, comp_name, loc,salary):
        super().__init__(comp_name, loc)
        self.salary = salary
    def Testing(self):
        super().work_time()
        print(f"Tester is working on Selenium & earning salary {self.salary}RS")   
d1 = Developer("TCS","Pune",50000)
t1 = Tester("TCS","Pune",67000)
print("Hierarchical Inheritance")
print("=============")
print(d1.comp_name)
print(t1.loc)
d1.Langauge()
t1.Testing()
#================================================================
#hirachical inheritance:: Grandparent>Parnt>child kind of relationship

"""
Class A is parent of class B & class B is parent of class C
class C can access the methods & attributes of class B & A through B
"""
class emp:
    def __init__(self,name,email_id):
        self.name = name
        self.email_id = email_id
    def emp_details(self):
        print(f"{self.name} with email {self.email_id} joined the company")
class lead(emp):
    def __init__(self, name, email_id,pro_name,emp_count):
        super().__init__(name, email_id)
        self.pro_name = pro_name
        self.emp_count = emp_count
    def project_details(self):
        print(f"{self.name} is working in team with {self.emp_count} employees & project is {self.pro_name}")
class manager(lead):
    def __init__(self, name, email_id, pro_name, emp_count,client):
        super().__init__(name, email_id, pro_name, emp_count) 
        self.client = client
    def client_details(self):
        super().emp_details()  #emp_detail method is direct acces from employee class
        super().project_details()  #project_details method is direct acces from lead class
        print(f"{self.name} is now working as a manager for {self.client} client.")
print("Multilevel Inheritance")
print("====================")
m1 = manager("Raman","raman@gmail.com","PTBLD",10,"US")
print(m1.name)
print(m1.pro_name)
print(m1.client)
m1.client_details() #calling clint_details method or function from manager class
#===============================================================================================
