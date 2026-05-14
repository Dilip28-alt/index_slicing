Python 3.12.4 (tags/v3.12.4:8e8a4ba, Jun  6 2024, 19:30:16) [MSC v.1940 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
#indexing

a="i am in class"
a[8]+a[9]+a[10]+a[11]+a[12]
'class'

a[2]+a[3]
'am'

a[1]
' '

a[1]+a[4]+a[7]
'   '
a[0]
'i'

...  
>>> a="simple is better than complex"
>>> a[-1]+a[-2]+a[-3]+a[-4]+a[-5]+a[-6]+a[-7]
'xelpmoc'
>>> a[23]+a[24]+a[25]+a[26]+a[27]+a[28]+a[29]
Traceback (most recent call last):
  File "<pyshell#14>", line 1, in <module>
    a[23]+a[24]+a[25]+a[26]+a[27]+a[28]+a[29]
IndexError: string index out of range
>>> a[22]+a[23]+a[24]+a[25]+a[26]+a[27]+a[28]
'complex'
>>> a[[23]]
Traceback (most recent call last):
  File "<pyshell#16>", line 1, in <module>
    a[[23]]
TypeError: string indices must be integers, not 'list'
>>> a[23,24]
Traceback (most recent call last):
  File "<pyshell#17>", line 1, in <module>
    a[23,24]
TypeError: string indices must be integers, not 'tuple'
>>> a[23],a[24]
('o', 'm')
>>> i="vijayawada"
>>> for(i=0;i.length();i++):
...     
SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?
>>> for j in i:
...     print(i)
... 
...     
vijayawada
vijayawada
vijayawada
vijayawada
vijayawada
vijayawada
vijayawada
vijayawada
vijayawada
vijayawada
for i in range(4):
    print(i)

    
0
1
2
3
i="vizag is city of destiny"
a[-7]+a[-6]+a[-5]+a[-4]+a[-3]+a[-2]+a[-1]
'complex'
i[-7]+i[-6]+i[-5]+i[-4]+i[-3]+i[-2]+i[-1]
'destiny'
a[-15]+a[-14]+a[-13]+a[-12]
'er t'
i[-15]+i[-14]+i[-13]+i[-12]
'city'
i[-24]+i[-23]+i[-22]+i[-21]+i[-20]
'vizag'
for j in i:
    print(i[j])

    
Traceback (most recent call last):
  File "<pyshell#35>", line 2, in <module>
    print(i[j])
TypeError: string indices must be integers, not 'str'
i = "vijayawada"

# Use range and len() to get integer indices (0, 1, 2...)
for j in range(len(i)):
    print(i[j])

SyntaxError: multiple statements found while compiling a single statement
i = "vijayawada"

# Use range and len() to get integer indices (0, 1, 2...)
for j in range(len(i)):
    print(i[j])

SyntaxError: multiple statements found while compiling a single statement
k = "vijayawada"

# Use range and len() to get integer indices (0, 1, 2...)
for j in range(len(k)):
    print(k[j])
    
SyntaxError: multiple statements found while compiling a single statement




#slicing
a="vijayawada"
a[0:3]
'vij'
a[:5]
'vijay'
a[5:]
'awada'
a[0:3] a[5:]
SyntaxError: invalid syntax
a[0:3],a[5:]
('vij', 'awada')
a="work hard until you succed"
a[20:25]
'succe'
a[20:26]
'succed'
a[5:9]
'hard'
a[0:4]
'work'
a[16:19]
'you'
i="the art of code"
i[-4:-1]
'cod'
i[-4:0]
''
i[-5:-1]
' cod'
i[-5]
' '
i[-5:]
' code'
i[-4]
'c'
i[-4:]
'code'
i[-4:4]
''
i[-15:-12]
'the'
i[-15:12]
'the art of c'
i="hi"
i.length()
Traceback (most recent call last):
  File "<pyshell#68>", line 1, in <module>
    i.length()
AttributeError: 'str' object has no attribute 'length'
i.len()
Traceback (most recent call last):
  File "<pyshell#69>", line 1, in <module>
    i.len()
AttributeError: 'str' object has no attribute 'len'
i.len
Traceback (most recent call last):
  File "<pyshell#70>", line 1, in <module>
    i.len
AttributeError: 'str' object has no attribute 'len'
i.length
Traceback (most recent call last):
  File "<pyshell#71>", line 1, in <module>
    i.length
AttributeError: 'str' object has no attribute 'length'
len(i)
2
