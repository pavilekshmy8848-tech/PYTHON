a=123
rev=0
copy=a
while copy!= 0:
    ld = copy%10      
    rev = (rev*10)+ld
    copy = copy//10
print("Reverse of the number is:", rev)
