# def fact(n):
#     if n==1:
#         return 1
#     else:
#         return(n*fact(n-1))
# f1=fact(5)
# print('factorial :',f1)

# def dec_bin(n):
#     if n>=1:
#         dec_bin(n//2)
#         print(n%2,end='')
# dec_bin(5)
 
# def fun(s):
#     if len(s)<=1:
#         return True
#     if s[0]!=s[-1]:
#         return False
#     return fun(s[1:-1])
# word="malayalam"
# if fun(word):
#     print('palindrome')
# else:
#     print('not a palindrome')

# def sum(n):
#     if n==0:
#         return 0
#     return n+sum(n-1)
# n=5
# print(sum(n))

# def fib(n):
#     if n==0:
#         return 0
#     if n==1:
#         return 1
#     return fib(n-1)+fib(n-2)
# n=5
# for i in range(n):
#     print(fib(i))

# def reverse(s):
#     if s=='':
#         return s
#     return reverse(s[1:])+s[0]
# word ='sky'
# print(reverse(word))