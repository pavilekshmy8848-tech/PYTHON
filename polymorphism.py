# class duck:
#     def talk(self):
#         print('quack j')
# class human:
#     def talk(self):
#         print('hello! hi!')
# def call_talk(obj):
#     obj.talk()
# x=duck()
# call_talk(x)
# x=human() 
# call_talk(x)
# x=dog()
# call_talk(x)

# class duck:
#     def talk(self):
#         print('quack')
# class human:
#     def talk(self):
#         print('hello ! hi!')
# class dog:
#     def bark(self):
#         print('bow,bow')
# def call_talk(obj):
#     if (hasattr(obj,'talk')):
#         obj.talk()
#     elif(hasattr(obj,'bark')):
#         obj.bark()
#     else:
#         print('wrong object')
# x=duck()
# call_talk(x)
# x=human()
# call_talk(x)
# x=dog()
# call_talk(x)

# class book1:
#     def __init__(self,pages):
#         self.pages=pages
#     def __add__(self,other):
#         return self.pages+other.pages
# class book2:
#     def __init__(self,pages):
#         self.pages=pages
# b1=book1(100)
# b2=book2(100)
# print('total pages:',b1+b2)

# class student:
#     def __init__(self,name,marks):
#         self.name=name
#         self.marks=marks
#     def __eq__(self,other):
#         return self.marks==other.marks
# s1=student('arjun',100)
# s2=student('vivek',200)
# s3=student('ramesh',100)
# if (s1==s2):
#     print('student 1 &student 2 have same marks')
# elif (s1==s3):
#     print('student 1 &student 3 have same marks')
# elif (s2==s3):
#     print("student 2 &student 3 have same marks")
# else:
#     print("not same")

# class A:
#     def __init__(self,a):
#         self.a=a
#     def __add__(self,o):
#         return self.a+o.a
# ob1=A(1)
# ob2=A(2)
# ob3=A('GEEKS')
# ob4=A('for')
# print(ob1+ob2)
# print(ob3+ob4)
# print(A.__add__(ob1,ob2))
# print(ob1.__add__(ob2))

# class complex:
#     def __init__(self,a,b):
#         self.a=a
#         self.b=b
#     def __add__(self,other):
#         return self.a+other.a,self.b+other.b
# ob1=complex(1,2)
# ob2=complex(2,3)
# ob3=ob1+ob2
# print(ob3)

# class A:
#     def __init__(self,a):
#         self.a=a
#     def __gt__(self,other):
#         return self.a>other.a
# ob1=A(2)
# ob2=A(3)
# if ob1>ob2:
#     print('ob 1 is greater than ob2')
# else:
#     print('ob2 is greter than ob1')

# class bankaccount:
#     def __init__(self,name,pin,balance=0):
#         self.name=name
#         self.pin=pin
#         self.balance=balance
#     def verify_pin(self,entered_pin):
#         return self.pin==entered_pin
#     def deposit(self,amount):
#         if amount>0:
#             self.balance+=amount
#             print('amount deposited:',amount)
#         else:
#             print('invalid amount')
#     def withdraw(self,amount):
#         if amount<=self.balance:
#             self.balance-=amount
#             print('amount withdrawn:',amount)
#         else:
#             print('insufficient balance')
#     def check_balance(self):
#         print('current balance:',self.balance)
# acc1=bankaccount('arjun','1234',5000)
# acc1.deposit(500)
# acc1.withdraw(1000)
# acc1.check_balance()

# class myclass:
#     def sum(self,a=None,b=None,c=None):
#         if(a!=None and b!=None and c!=None):
#             print('sum of three',a+b+c)
#         elif(a!=None and b!=None):
#             print('sum of two:',a+b)
#         else:
#             print("enter atleast two argument")
# m=myclass()
# m.sum(10,20,30)
# m.sum(10,20)
# m.sum(10)

# import math
# class square:
#     def area(self,x):
#         print('area of square:',x*x)
# class circle (square):
#     def area(self,x):
#         print('area of circle:',math.pi*x*x)
# c=circle() 
# c.area(10)

