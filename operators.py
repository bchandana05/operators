Python 3.14.0 (tags/v3.14.0:ebf955d, Oct  7 2025, 10:15:03) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#arthemetic operators
#+,-,*,//,/,**,%
a=5
b=6
print(a+b)
11
print(a-b)
-1
print(a*b)
30
print(a//b)
0
print(a/b)
0.8333333333333334
print(a**b)
15625
print(a%b)
5
#assingnment operators
a=10
b=9
a+=b
a
19
a-=2
a
17
a*=5
a
85
a//=3
a
28
a/=2
a
14.0
a**=4
a
38416.0
a%=2
a
0.0
a=20
b=25
b+=a
b
45
\
b-=2
b
43
b*=5
b
215
b//=2
b
107
b//=2
b
53
b**=3
b
148877
b%=1
v
Traceback (most recent call last):
  File "<pyshell#44>", line 1, in <module>
    v
NameError: name 'v' is not defined
b%=1
b
0
#comparision
a=2
b=5
a<b
True
a>b
False
a<=b
True
a>=b
False
a!=b
True
a==b
False
a=4
b=4
a==b
True
a!=b
False
#logical operatorsa
a=26
b=15
a<b and b>a
False
a>b and a<b
False
a>b
True
a>b and b<a
True
a<=b and b>=a
False
a<=b and b>=a
False
#not
a<b or a>b
True
a!=b or b!=a
True
#identify operators
a=5
if type of (a) is int:
    
SyntaxError: invalid syntax
if type(a) is int:
...     print("it is int")
... 
...     
it is int
>>> a=5.0
>>> if type(a) is float
SyntaxError: expected ':'
>>> if type(a) is 'float'
SyntaxError: expected ':'
>>> if type(a) is float:
...     print("it is float")
... 
...     
it is float
>>> #membership
>>> a=1,2,3,4,5,6,10
>>> if 10 in a:
...     print(10)
... 
...     
10
\
>>> if 20 in a:
...     print(20)
... 
...     
\
>>> 
>>> 
>>> #bitwise
>>> a=6
... b=7
... a&b
... 6
... bin(6)
... '0b110'
... bin(7)
... '0b111'
... a=7
... b=8
... a/b
... 0.875
... a or b
... 7
... a=9
... b=8
... a^b
... 1
SyntaxError: multiple statements found while compiling a single statement
