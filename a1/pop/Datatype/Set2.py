'''
title:
example for
set datatype set and frozenset

# 'set' datatype sign is set of open and close curly braces like{}
# 'frozenset' datatype process with frozenset fucntion and set of open and close curly braces like{}

'type' function return value or variable datatype
'''

x={"aa", "bb", "cc", "BB", "cc", "bb"}
y=frozenset({"aa", "bb", "cc", "BB", "cc", "bb"})

print(x)

print(y)

print(x.update({}))

'''
output:
------
{'cc', 'BB', 'bb', 'aa'}
frozenset({'cc', 'BB', 'bb', 'aa'})
None
'''
