# s={"a","b","c"}
# s.add("d")
# print(s)

# x={'a','b','c'}
# y={'a','e'}
# x.update(y)
# print(x)

# x={'a','b','c'}
# x.pop()
# print(x)

# x={'a','b','c'}
# x.remove('a')
# print(x)

# x={'a','b','c'}
# x.discard('a')
# print(x)

# x={'a','b','c'}
# x.discard('d')
# print(x)

# x={'a','b','c'}
# y={'c','d'}
# z=x.union(y)
# print(z)

# x={'a','b','c'}
# y={'c','d'}
# z={'d','e'}
# w=x.union(y,z)
# print(w)

# x={'a','b','c'}
# y={'c','d'}
# z=x.intersection(y)
# print(z)

# x={'a','b','c'}
# y={'f','e','d','c','b','a'}
# z=x.issubset(y)
# print(z)

# x={'f','e','d','c','b','a'}
# y={'a','b','c'}
# z=x.issuperset(y)
# print(z)

# x={'a','b','c'}
# y={'g','m','f'}
# z=x.isdisjoint(y)
# print(z)

# x={'a','b','c'}
# y={'g','m','a'}
# z=x.difference(y)
# print(z)

# x={'a','b','c'}
# y={'g','m','a'}
# z=x.symmetric_difference(y)
# print(z)

# s={'10','20','30','40'}
# fs=frozenset(s)
# print(fs)
# print(type(fs))
# fs.add('hello')
# fs.add('world')

#  dict

# d1={'name':'abcd','age':20,'dept':'computer'}
# print(len(d1))

# d1={'name':'abcd','age':20}
# print(d1)
# print('type casting to string=',str(d1))

# d1={'name':'abcd'}
# print(type(d1))

# d1={'name':'abcd','age':20}
# print(d1)
# d1.clear()
# print(d1)

# d1={'name':'abcd','age':20}
# print('d1 before copy',d1)
# print('id:',id(id))
# d2=d1.copy()
# print('d1 after copy',d2)
# print(id(d2))

# d1={'name':'abcd','age':20}
# print(d1.keys())

# d1={'name':'abcd','age':20}
# print(d1.values())

# d1={'name':'abcd','age':20}
# print(d1.items())

# d1={'name':'abcd','age':20}
# d2={'course':'be'}
# d1.update(d2)
# print(d1)

# d1={'name':'abcd','age':20}
# print(d1.get('age'))
# print(d1.get('phone'))
# print(d1.get('phone',12345))

# d1={'name':'abcd','age':20}
# print('set key value of (age)in dictionary d1=',d1.setdefault('age'))
# print('set key value of (phone)in dictionary d1=',d1.setdefault('phone'))

# l1=['Name','Age']
# d1=dict.fromkeys(l1)
# d2=dict.fromkeys(l1,('abcd',20))
# print(d1)
# print(d2)

# d1={'name':'abcd','age':20}
# print(d1.pop('name'))
# print(d1)
# print(d1.pop('dept',None))
# print(d1.pop('dept'))

# l=(10,)
# print(type(l))