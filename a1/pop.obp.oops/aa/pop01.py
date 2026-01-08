#procedural oriented programming language
#pop provide less security to programming language properities(variable, function)

try:
    fno=int(input('Enter first number:'))
except Exception as e:
    print('Error:', e)
    fno=0

try:
    sno=int(input('Enter second number:'))
except Exception as e:
    print('Error:', e)
    sno=0

print(f"{fno} + {sno} = {fno + sno}")

'''
input-output-1
Enter first number:56
Enter second number:63
56 + 63 = 119

input-output-2
Enter first number:fox
Error: invalid literal for int() with base 10: 'fox'
Enter second number:63
0 + 63 = 63

input-output-3
Enter first number:56
Enter second number:box
Error: invalid literal for int() with base 10: 'box'
56 + 0 = 56

input-output-4
Enter first number:fox
Error: invalid literal for int() with base 10: 'fox'
Enter second number:box
Error: invalid literal for int() with base 10: 'box'
0 + 0 = 
'''
