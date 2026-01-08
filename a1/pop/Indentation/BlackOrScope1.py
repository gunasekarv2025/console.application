'''
title:
example for
Indentation like Block or Scope

Indentation develop definition part
'''

def uproc():
    print("Sub-program (uproc) indentation")
    return

def ufunc():
    print("Sub-program (ufunc) indentation")
    return 0

print("Main program started")

uproc

ufunc()

print("Main program ended")

'''
output:
------
Main program started
Sub-program (ufunc) indentation
Main program ended
'''
