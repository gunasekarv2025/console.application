"""
title:
differentiate List and Tuple datatype

List is mutable whereas Tuple is immutable
"""

L=["sun", "mon", "tue"]
t=("jan", "feb", "mar")

print(L)
print(t)

print(L[1])
print(t[1])

L[1]='sat'
print(L[1])

t[1]='dec'

print(t[1])

'''
output:
['sun', 'mon', 'tue']
('jan', 'feb', 'mar')
mon
feb
sat
t[1]='dec'
TypeError: 'tuple' object does not support item assignment
'''
