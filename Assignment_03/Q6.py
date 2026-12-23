#write a prog. to display: data type, memory address, size in bytes of a variable entered by the user

from sys import getsizeof
value = input('Enter a  value:')

print('data type:', type(value))
print('memory address:', id(value))
print('size in bytes:', getsizeof(value))
