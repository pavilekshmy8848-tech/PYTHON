# def add():
#     num1=int(input("enter num1"))
#     num2=int(input('enter num2'))
#     sum=num1+num2
#     print(sum)
# add()

# def add(num1,num2):
#     sum=num1+num2
#     print(sum)
# add(15,30)

# def add(num1,num2):
#     sum=num1+num2
#     return sum
# data=add(30,40)
# print(data) 

# def check(num):
#     if num%2==0:
#         print("even")
#     else:
#         print('odd')
# check(20)
# check(25)

# def check(n1,n2,n3):
#     sum=n1+n2+n3
#     print(sum)
# check(10,20,10)

# def fun(name,age):
#     print('my name is'+name)
#     print('age is'+age)
# fun('sneha','20')

# def fun(n1):
#     cube=n1**3
#     print(cube)
# fun(3)

# def prime(n):
#     count=0
#     for i in range(1,n+1):
#         if n%1==0:
#             count+=1
#     if count==2:
#             print('prime')
#     else:
#             print('not prime')
# prime(2)
# prime(5)

# def fact(n):
#     f=1
#     for i in range(1,n+1):
#         f=f*i
#     print("factorial({0}is{1})".format(n,f))
# fact(5)
# fact(10)

# def rev_num(n):
#     r=0
#     while(n!=0):
#         d=n%10
#         r=r*10+d
#         n=n//10
#     return r
# n=int(input('enter a number:'))
# r=rev_num(n)
# print('reverse:',r)

# def mul_div(a,b):
#     c=a*b
#     d=a/b
#     return c,d
# x,y=mul_div(20,10)
# print(x,y)

# def sqr(n):
#     m=n**2
#     return m
# x=sqr(2)
# print(x)

# num1=int(input('enter number 1'))
# num2=int(input("enter number 2"))
# if (num1>num2):
#     print("number 1 is largest",num1)
# elif(num2>num1):
#     print("number 2 is largest ",num2)
# else:
#     print('both numbers are equal')
    
# num1=int(input("enter num1"))
# num2=int(input("enter num2"))
# num3=int(input("enter num3"))
# if (num1>num2)&(num1>num3):
#     print("number 1 is largest")
# elif(num2>num1&num2>num3):
#     print("number 2 is largest")
# else:
#     print('number 3 is largest')

# def count_vowels(string):
#     vowels='aeiouAEIOU'
#     count=0
#     for i in string:
#         if i in vowels:
#             count+=1
#     return count
# print(count_vowels('apple'))

# n=input("enter a string")
# def check(n):
#     if n==n[::-1]:
#         print('palindrome')
#     else:
#         print('not a palindrome')
# check(n)

# def check(num):
#     if num==num[::-1]:
#         print('palindrome')
#     else:
#         print('not a palindrome')
# check('313')
# check('675')


# def digit(num1,num2):
#     sum=num1+num2
#     print('sum=',sum)
# digit(10,20)

# n=int(input('enter a num'))
# def check():
#     f0=0
#     f1=1
#     if n==1:
#         print('0')
#     elif n==2:
#         print(f0,'\t',f1)
#     else:
#         print(f0,'\t',f1,end='\t')
#         for i in range(1,n-1):
#             f0,f1=f1,f0+f1
#             print(f1,end='\t')
# check()

# def check(str):
#     count=0
#     for i in str.split():
#         count+=1
#     return count
# print(check('hello world'))

# def check(a,b):
#     gcd=1
#     for i in range(1,min(a,b)+1):
#         if a%i==0 and b%i==0:
#             gcd=i
#     return gcd
# print(check(20,28))

# def lcm(a,b):
#     greater=max(a,b)
#     while True:
#         if greater%a==0 and greater%b==0:
#             return greater
#         greater +=1
# print(lcm(20,28))
        
# def ch(s):
#     count1=0
#     count2=0
#     for i in s:
#         if i.isupper():
#             count1+= 1
#         elif i.islower():
#             count2+= 1
#     return count1,count2
# u,l=ch('HEllo WOlrd')
# print('uppercase',u)
# print('lowercase',l)
    

# def check(s):
#     list=[]
#     for i in s:
#         if i not in list:
#            list.append(i)
#     return list
# numbers=[1,2,3,4,4,4,5,5]
# print(check(numbers))
 



# n=int(input('enter 3 digit no'))
# def check():
#     sum,temp=0,n
#     while temp>0:
#         digit=temp%10
#         sum=sum+digit**3
#         temp=temp//10
#     if sum==n:
#        print('armstrong')
#     else:
#        print("not a armstrong")
# check()

# l=[1,2,3]
# m=[2,3,4,5]
# def check():
#     l.extend(m)
#     print(l)
# check()

# l=[2,5,1,4,3]
# def check(s):
#     n=len(s)
#     for i in range(n):
#         for j in range(i+1,n):
#             if s[i]>s[j]:
#                 s[i],s[j]=s[j],s[i]
#     return s
# print(check(l))

# num1=int(input("enter no1:"))
# num2=int(input("enter no2:"))
# num3=int(input('enter no3:'))
# def check():
#     if (num1>num2 and num1<num3)or(num1<num2 and num1>num3):
#         print('second largest no:',num1)
#     elif(num2>num1 and num2<num3) or(num2<num1 and num2>num3):
#         print('second largest no:',num2)
#     else:
#         print("second largest number is:",num3) 
# check()

