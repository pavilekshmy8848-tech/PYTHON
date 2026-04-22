# l1=['a','b','c','d']
# l2=['b','c','d','e']
# s1=set(l1)
# s2=set(l2)
# s3=s1.intersection(s2)
# s4=list(s3)
# print(s3)

# d1={'a':10,'b':20,'c':30,'d':40,'e':50}
# print('keys=',d1.keys())
# print('values=',d1.values())
# print('key values=',d1.items())
# s=sum(d1.values())
# print('sum=',s)

# x={}
# n=int(input('enter no of players:'))
# for i in range(n):
#     name=input('enter name:')
#     score=int(input('enter score:'))
#     d1={name:score}
#     x.update(d1)
# print('players:',x.keys())
# print('scores:',x.values())
# n1=input('enter name of players:')
# s=x.get(n1,-1)
# if s!=-1:
#         print('scores:{1}made by{0}'.format(n1,s))
# else:
#         print('players not found')

# c={'a':'apple','b':'ball'}
# for i in c.values():
#     print(i)
# for i in c.keys():
#     print(i)
# for i,j in c.items():
#     print(i,j)

# s='commpputer'
# d={}
# for i in s:
#     d[i]=d.get(i,0)+1
# print(d)

# m=int(input('enter number:'))
# for i in range(2,m+1):
#     count=0
#     for j in range(1,i+1):
#         if(i%j)==0:
#             count+=1
#     if(count==2):
#         print('\t',i,end='')

# n=int(input('enter step:'))
# f0=0
# f1=1
# if(n==1):
#     print('0')
# elif n==2:
#     print(f0,'\t',f1)
# else:
#     print(f0,'\t',f1,end='\t')
#     for i in range(1,n-1):
#         f0,f1=f1,f0+f1
#         print(f1,end='\t')

# n=int(input('enter 3 digit no:'))
# sum,temp=0,n
# while temp>0:
#     digit=temp%10
#     sum=sum+digit**3
#     temp=temp//10
# if sum==n:
#     print('armstrong')
# else:
#     print('not armstrong')

# x=int(input('enter perfect cube number:'))
# num=0
# print(abs(x))
# while num**3<abs(x):
#     num=num+1
# print(num)
# if num**3!=abs(x):
#     print(x,"is not perfect cube value")
# else:
#     if (x<0):
#             num=-num
#     print(x,'is perfect cube value of',num)

# print('hello world')

# num1=2
# num2=4
# sum=num1+num2
# print('sum=',sum)

# n=int(input('enter a number'))
# m=n**0.5
# print('square root=',m)


# a=5
# b=6
# area=(a*b)/2
# print('area is ',area)

