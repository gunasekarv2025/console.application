"""
title:
example for id function

'id' function find variable address
"""

print(5, "address: ", id(5))
print(5, "address: ", id(5))

x=9
y=9

print(x, " address: ", id(x))
print(y, " address: ", id(y))

'''
output:
------
5 address:  140718897185832
5 address:  140718897185832

9  address:  140718897185960
9  address:  140718897185960
'''
