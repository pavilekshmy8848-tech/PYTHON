# n=int(input('enter a number'))
# if n%2==0:
#     print('even')
# else:
#     print('odd')

# a=int(input('enter num1='))
# b=int(input('enter num2='))
# sum=a+b
# print('sum=',sum)

# num1=int(input('enter num1='))
# num2=int(input('enter num2='))
# num3=int(input('enter num3='))
# if (num1>num2)and(num1>num3):
#     print('num1 is largest number',num1)
# elif(num2>num1)and(num2>num3):
#     print("num 2 is the largest number",num2)
# else:
#     print("num3 is the largest")

# def check(n):
#     if n==n:
#         print('palindrome')
#     else:
#         print('not a palindrome')
# check(121)
# check(321)

# def ch(s):
#     count1=0
#     count2=0
#     for i in s:
#         if i.isupper():
#             count1+=1
#         if i.islower():
#             count2+=1
#     return count1,count2
# u,l=ch('AppLe')
# print('upper =',u)
# print('lower=',l)

# n=int(input('enter how many  number:'))
# sum=0
# for i in range(1,n+1):
#     sum=sum+i
# print(sum)

# def check(n):
#     if n%2==0:
#         print('even num')
#     else:
#         print('odd num')
# check(6)
# check(9)

# n=[4,7,1,9,3]
# num=n[0]
# for i in n:
#     if i>num:
#         num=i
# print('largst num is',num)

# def check(n):
#     vowel='aeiouAEIOU'
#     count=0
#     for i in n:
#         if i in vowel:
#            count+=1
#     return count 
# str=check('python')
# print(str)

# n=int(input('enter a numb:'))
# f0=0
# f1=1
# if(n==1):
#     print('0')
# elif(n==2):
#     print(f0,'\t',f1)
# else:
#     print(f0,'\t',f1,end='\t')
#     for i in range(1,n-1):
#         f0,f1=f1,f0+f1
#         print(f1,end='\t')

# def prime(n):
#     count=0
#     for i in range(1,n+1):
#         if n%i==0:
#             count+=1
#     if count==2:
#         print('prime')
#     else:
#         print('not prime')
# prime(2)
# prime(4)


# def check(s):
#     list=[]
#     for i in s:
#         if i not in list:
#             list.append(i)
#     return list
# numbers=[1,2,3,4,4,5]
# print(check(numbers))

# def fact(n):
#     f=1
#     for i in range(1,n+1):
#         f=f*i
#     print('factorial({0})is{1}'.format(n,f))
# fact(5)
# fact(10)


# def check(str):
#     count=0
#     for i in str.split():
#         count+=1
#     return count
# print(check('python is easy'))


# n=[10,20,5,8,15]
# first=second=0
# for i in n:
#     if i>first:
#         first=second
#         first=i
#     elif i>second and i!=first:
#         second=i
# print('second largest num',second)


# n=input('enter a string')
# rev=''
# for i in n:
#     rev=i+rev
# print(rev)

# x=[]
# n=int(input('how many number of elements'))
# for i in range(1,n+1):
#     i=eval(input('enter numbers'))
#     x.append(i)
# print(x)
# v=int(input('enter number to count'))
# c=0
# for i in x:
#     if i==v:
#         c+=1
# print('occurences are:',c)


# def add(num1,num2):
#     return num1+num2
# def sub(num1,num2):
#     return num1-num2
# def mul(num1,num2):
#     return num1*num2
# def div(num1,num2):
#     return num1/num2
# while True:
#     print("####")
#     print("calculator")
#     print("1:addition")
#     print("2:substraction")
#     print("3:multiplication")
#     print("4:division")
#     print("5:quit")
#     option=input("select your option 1,2,3,4,5")
#     if option=='5':
#         print("exiting program")
#         break
#     if option in ('1','2','3','4'):
#         num1=float(input('enter your first num:'))
#         num2=float(input("enter your second num:"))
#         if option=='1':
#             print('result:',add(num1,num2))
#         if option=='2':
#             print("result:",sub(num1,num2))
#         if option=='3':
#             print('result:',mul(num1,num2))
#         if option=='4':
#             print('result:',div(num1,num2))
#         else:
#             print('invalid option')



# todo_list=[]
# def addlist():
#     item=input('enter a new task:')
#     todo_list.append(item)
#     print(f'{item}added to the todolist')
# def displaylist():
#         print('-----')
#         print('TO DO LIST')
#         print("------")
#         for index,item in enumerate (todo_list,start=1):
#             print(f"{index}-{item}")
# def removelist():
#         displaylist()
#         index=int(input("enter your item number to remove:"))-1
#         if 0<=index<len(todo_list):
#             removed_item=todo_list.pop(index)
#             print(f"{removed_item}removed from the list")
#         else:
#             print('invalid input')
# while True:
#     print('#####')
#     print('TO DO LIST APP')
#     print('#####')
#     print('1-add to list')
#     print('2-display list')
#     print("3-remove from list")
#     print('4-exit')
#     option=input('select your option')
#     if option=='1':
#        addlist()
#     elif option=='2':
#         displaylist()
#     elif option=='3':
#         removelist()
#     elif option=='4':
#         print('exit')
#         break
#     else:
#         print('invalid option')
