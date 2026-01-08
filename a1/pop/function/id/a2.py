"""
title:
example for id function

'id' function find variable address
"""

print([5,], " address: ", id([5,]))
print([5,], " address: ", id([5,]))

x=[9,]
y=[9,]

print(x, " address: ", id(x))
print(y, " address: ", id(y))

'''
output:
------
[5]  address:  1818116406400
[5]  address:  1818161012288

[9]  address:  1818116448448
[9]  address:  1818161012288
'''
