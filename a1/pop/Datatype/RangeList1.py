'''
title:
example for
range datatype develop with list function
'''

x=range(5)
y=range(9, 0, -1)

i=range(0, 9, 2)
j=range(1, 9, 2)

print(x)

print(y)

print(list(y))

print(list(i))

print(j)

print(list(j))
'''
output:
------
range(0, 5)
range(9, 0, -1)
[9, 8, 7, 6, 5, 4, 3, 2, 1]
[0, 2, 4, 6, 8]
range(1, 9, 2)
[1, 3, 5, 7]
'''
