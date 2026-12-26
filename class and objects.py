class FCT:
    #2. Instance Attribute
    #A variable that belongs to a particular object (st_id,name,course)
    def __init__(self, st_id, name, course):
    #Constructor in Python (__init__):A constructor is a special method that is automatically called when an object is created.
#  Purpose of constructor:
#- Initialize object attributes.
#- Assign values when creating objects.
#- Prepare an object for use
        self.st_id = st_id
        self.name = name
        self.course = course

    def info(self):
        print(f"{self.name} is enrolled for {self.course}")

#object creating outside the class after definig the class
# Creating objects
s1 = FCT(101, "ram", "da")
s2 = FCT(102, "sham", "java")

# Calling methods
s1.info()
s2.info()





class company:

    # Class attributes :constance (same/generic) for all objects
    company_name = "Infosys"
    location = "Hinjavadi, Pune"

    # Instance attributes #vary instance to instance
    def __init__(self, emp_name, emp_id):
        self.emp_name = emp_name
        self.emp_id = emp_id

    # Class method :A class method is a method that belongs to the class and works with class-level attributes. It is defined using the @classmethod decorator and takes cls as its first parameter instead of self.
   ''' 
1. Class methods use the @classmethod decorator.
2. They take cls as the first parameter.
3. They can access class attributes.
4. They can modify class attributes.
5. They can be called using the class name without creating an object.
6. They can also be called using an object'''
    @classmethod #decored are exdended part of functions
    def company_info(cls):
        print(f"{cls.company_name} is an MNC company, Located in {cls.location}")

    # Static method :A static method is a method defined inside a class using the @staticmethod decorator.
    #  It does not require self or cls as its first parameter and can accept variables or parameters directly without accessing instance or class attributes automatically.
    @staticmethod
    def Welcome():
        print("Welcome to MNC company page!!")
        #method with instance and other attributes we need provide seprate parameter 

    def performance(self,score): #score is input parmeter not class atributse

        if score==("A"):
            print(f"congratution {self.emp_name} you are eligible for 15% hike")
        elif score==("B"):
            print(f"congratulation {self.emp_name} you are promoted!!")
        else:
            print(f"sorry {self.emp_name} your performance is low please contact your manager")


#
# Creating objects
e1 = company("raman", 67763)
e2 = company("Naman", 76778)

# Calling methods
e1.Welcome()
e1.company_info()
e1.performance("A") #we need provide parameter seprate
print("+++++++")
e2.Welcome()
e2.company_info()
e2.performance("C")

print(e1.emp_name)
print(e1.emp_id)

print(e2.emp_name)
print(e2.emp_id)

