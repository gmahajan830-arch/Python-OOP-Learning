"""
Polymorphism in Python
1. What is Polymorphism in Python?
Polymorphism is an OOP concept in which one name or method can have different behaviours depending on the object or situation.

The word Polymorphism comes from two words:
Poly = Many
Morphism = Forms

In simple words: One thing, many forms.
Real-life example
Consider a person:
At home → A person behaves as a family member.
At college → A person behaves as a student.
At work → A person behaves as an employee.

The same person has different behaviours in different situations."""
#==============================================================================
"""
Polymorphism: Poly>>many, morphs>>forms
The one which has many forms is called polymorphic & the mechanism 
is called a polymorphism
"""

#1) Operator overriding: Same operator but 
# behaves differently for different data types
x = 5
y = 10
print(x+y)     #15(addition)
x = "Hi"
y = "Hello"
print(x+y)      #"HiHello"(concatination)
l1 = [10,2,3]
l2 = [30,40,50]
print(l1+l2)    #[10,2,3,30,40,50](merging elements)

#2) Function poymorphism: same function but behaves differently
#for different data types
print(len("hello")) #(5)counting no. of characters in the given string
print(len(["hello",1,2,3]))#(4)counting no. of elements in the list
print(len({"name":"Ram","age":23}))#(2)counting no.of keys"""
