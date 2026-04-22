# class myclass:
#     def calculate(self,x):
#         print('square:',x*x)
# obj1=myclass()
# obj1.calculate(2)
# obj2=myclass()
# obj2.calculate(3)
# obj3=myclass()
# obj3.calculate(4)

# from abc import*
# class myclass(ABC):
#     @abstractmethod
#     def calculate(self,x):
#         pass
# class sub1(myclass):
#     def calculate(self,x):
#         print('square:',x*x)
# class sub2(myclass):
#     def calculate(self,x):
#         print('square root',x ** 0.5)
# class sub3(myclass):
#     def calculate(self,x):
#         print('cube root',x**3)
# obj1=sub1()
# obj1.calculate(16)
# obj2=sub2()
# obj2.calculate(16)
# obj3=sub3()
# obj3.calculate(16)

# from abc import*
# class wholesaler(ABC):
#     def text_books(self):
#         print('order for textbooks of class X')
#     @abstractmethod
#     def stationary(self):
#         pass
# class retailer1 (wholesaler):
#     def stationary(self):
#         print('orde for pens')
# class retailer2(wholesaler):
#     def stationary(self):
#         print('order for papers')
# r1=retailer1()
# r2=retailer2() 
# print('retailer1')
# r1.text_books()
# r1.stationary()
# print('retailer2')
# r2.text_books()
# r2.stationary

# from abc import*
# class wholesaler(ABC):
#     @abstractmethod
#     def text_books(self):
#         pass
#     @abstractmethod
#     def stationary(self):
#         pass
# class retailer1(wholesaler):
#     def text_books(self):
#         print('order for textbooks of class x')
#     def stationary (self):
#         print('order for pens')
# class retailer2(wholesaler):
#     def text_books(self):
#         print('order for textbooks of class IV')
#     def stationary(self):
#         print('order for paper')
# r1=retailer1()
# r2=retailer2()
# print('retailer1')
# r1.stationary()
# r1.text_books()
# print('retailer2')
# r2.text_books()
# r2.stationary()

# class Item():
#     def __init__(self,name,price,qty):
#         self.name=name
#         self.price=price
#         self.qty=qty
# class shoppingcart():
#     def __init__(self):
#         self.cart=[]
#     def add_item(self,name,price,qty):
#         item=Item(name,price,qty)
#         self.cart.append(item)
#         print(name,'added to cart')
#     def remove_item(self,name):
#         for item in self.cart:
#             if item.name==name:
#                 self.cart.remove(item)
#                 print(name,'item removed')
#                 return
#         print('item not found')
#     def total_price(self):
#         total=0
#         for item in self.cart:
#             total+=item.price*item.qty
#         print('total=',total)
# c=shoppingcart()
# c.add_item('apple',20,2)
# c.add_item('milk',30,2)
# c.remove_item('apple')
# c.total_price()

# class Movie:
#     def __init__(self,name,price,seats):
#         self.name=name
#         self.price=price
#         self.seats=seats
# class ticket:
#     def __init__(self,movie,qty):
#         self.movie=movie
#         self.qty=qty
#     def total_cost(self):
#         return self.movie.price*self.qty
# class bookingsystem:
#     def __init__(self):
#         self.movies=[]
#         self.bookings=[]
#     def add_movies(self,name,price,seats):
#         m=Movie(name,price,seats)
#         self.movies.append(m)
#     def show_movies(self):
#         for m in self.movies:
#             print(m.name,'-price:',m.price,'-seats:',m.seats)
#     def book_tickets(self,movie_name,qty):
#         for m in self.movies:
#             if m.name==movie_name:
#                 if m.seats>=qty:
#                     m.seats-=qty
#                     t=ticket(m,qty)
#                     self.bookings.append(t)
#                     print('Ticket booked for',movie_name)
#                     print ('total cost=',t.total_cost())
#                     return
#                 else:
#                     print('not enough seats')
#                     return
#         print('movie nor found')
# system=bookingsystem()
# system.add_movies('leo',150,10)
# system.add_movies('avatar',200,5)
# system.show_movies()
# system.book_tickets('leo',2)
# system.show_movies

# class employee:
#     def __init__(self,name,monthly_salary):
#         self.name=name
#         self.monthly_salary=monthly_salary
#     def yearly_salary(self):
#         return self.monthly_salary*12
#     def display(self):
#         print('employee name=',self.name)
#         print('monthly salary=',self.monthly_salary)
#         print('yearly salary=',self.yearly_salary())
# e=employee('arjun',25000)
# e.display()

# class schoolmember:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
#     def display_basic(self):
#         print('name:',self.name)
#         print('age:',self.age)
# class teacher(schoolmember):
#     def __init__(self, name, age,subject,salary):
#         super().__init__(name, age)
#         self.subject=subject
#         self.salary=salary
#     def display_teacher(self):
#         self.display_basic()
#         print('subject:',self.subject)
#         print('salary:',self.salary)
# class student(schoolmember):
#     def __init__(self, name, age,grade,marks):
#         super().__init__(name, age)
#         self.grade=grade
#         self.marks=marks
#     def display_student(self):
#         self.display_basic()
#         print('grade:',self.grade)
#         print('marks:',self.marks)
# t1=teacher('Rahul',35,'maths',40000)
# s1=student('Anu',16,'10th',92)
# t1.display_teacher()
# print()
# s1.display_student()
