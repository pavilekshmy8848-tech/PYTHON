# try:
#     print(x)
# except:
#     print('an excepton occured')

# try:
#     print(x)
# except NameError:
#     print('variable x is not defined')
# except:
#     print('something else went wrong')

# try:
#     print('hello')
# except:
#     print('something went wrong')
# else:
#     print('nothing went wrong')

# try:
#     print(x)
# except:
#     print('something went wrong')
# finally:
#     print("the 'try except'is finished") 

# x=-1
# if x<0:
#     raise Exception('sorry ,no numbers below zero')

# x='hello'
# if not type(x)is int:
#     raise TypeError('only integers are allowed')

# try:
#     a=10
#     b=0
#     print(a/b)
# except ZeroDivisionError:
#     print('you cannot divide by zero!')

# try:
#     num=int(input('enter a number:'))
#     print(10/num)
# except ValueError:
#     print('that was not a valid number.')
# except ZeroDivisionError:
#     print('zero is not allowed')

# try:
#     num=int(input('enter a number:'))
# except ValueError:
#     print ('invalid input.')
# else:
#     print('you entered:',num)

# age=-5
# if age<0:
#     raise ValueError('age cannot be negative')

