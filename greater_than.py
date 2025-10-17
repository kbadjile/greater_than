Python 3.13.9 (tags/v3.13.9:8183fa5, Oct 14 2025, 14:09:13) [MSC v.1944 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license" for more information.
>>> def greater_than(x, y):
...     if x > y:
...         return True
...     else:
...         return False
... # Main section of the program
... a = 2
... b = 3
... # call the function and store the result
... result = greater_than(a, b)
... # print the result
... print(f"The statement {a} is greater than {b} is {result}")
...
The statement 2 is greater than 3 is False
>>> # Additional tests
>>> a = 10
>>> b = 6
>>> result = greater_than(a, b)
>>> print(f"The statement {a} is greater than {b} is {result}")
The statement 10 is greater than 6 is True
>>>