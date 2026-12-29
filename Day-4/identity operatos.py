Python 3.11.9 (tags/v3.11.9:de54cf5, Apr  2 2024, 10:12:12) [MSC v.1938 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
Python 3.11.9 (tags/v3.11.9:de54cf5, Apr  2 2024, 10:12:12) [MSC v.1938 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
#str list tuple set dict
#str list tuple set dict

s = 'python programming'
'python' in s
True
'm' in s
True
'g'in s
True
's' in s
False
'p' in s
True
'i' not in s
False
l = [1,2,3,4]
4 in l
True
5 in l
False
3 in l
True
4 is not l
True
s = {1,2,3}
2 in s
True
4 in l
True
1 in l
True
5 is not l
True
d={1:10,2:20,3:30,4:40}
1 in d
True
1o in d
SyntaxError: invalid decimal literal
10 in d
False
2 in d
True
40 in d
False
SyntaxError: invalid syntax
c = 'code'
'0' in c
False
'o' in c
True
True
True
l = [1,2,3,4,5]
SyntaxError: invalid decimal literal
l=[1,2,3,4,5]
m=[1,2,3,4,5]
l==m
True
l is m
False
id(l)
2082334250176
id(m)
2082334429184
n = l
n
[1, 2, 3, 4, 5]
n.append(10)
n
[1, 2, 3, 4, 5, 10]
l
[1, 2, 3, 4, 5, 10]
l is not m
True
l is not n
False
False
False
8&9
8
12&13
12
7&14
6
7|14
15
7^14
9
2<<4
32
32>>2
8
~32
-33
~64
-65
~55
-56
# input formating
name=input()
xyz
name
'xyz'
name=input("Enter the name: ")
Enter the name: bashaaaaaaaaaaaaaaaa
name
'bashaaaaaaaaaaaaaaaa'
name = ("Enter the name: ")
name = input("Enter the name: ")
Enter the name: 1234567890
name
'1234567890'
#
KeyboardInterrupt
#name = input("Enter the name: ") or name = input()
mark = input("Enter the marks: ")
Enter the marks: 100
marks
Traceback (most recent call last):
  File "<pyshell#35>", line 1, in <module>
    marks
NameError: name 'marks' is not defined. Did you mean: 'mark'?
mark
'100'
int(mark)
100
mark = int(input("Enter the marks: "))
Enter the marks: 1000
mark
1000
type(mark)
<class 'int'>
price = float(input("Enter the marks: "))
Enter the marks: 999.9
mark
1000
price
999.9
type(price)
<class 'float'>
names = input()
b c f t y e d s 
>>> names
'b c f t y e d s '
>>> names = input().split(' ')
a bb aaa ejegyu njkhui 
>>> names
['a', 'bb', 'aaa', 'ejegyu', 'njkhui', '']
>>> names = input().split('')
names
Traceback (most recent call last):
  File "<pyshell#49>", line 1, in <module>
    names = input().split('')
ValueError: empty separator
>>> names = input().split()
basha khaja manoj vdghdugy 
>>> names
['basha', 'khaja', 'manoj', 'vdghdugy']
>>> marks = input().split()
 1 2 3 4 5 6 7 8 9 0 0 0 0 0 
>>> mark
1000
>>> marks
['1', '2', '3', '4', '5', '6', '7', '8', '9', '0', '0', '0', '0', '0']
>>> map(int,input().split())
 3 4 55 6 7
<map object at 0x000001E4D4CE3340>
>>> marks = list(map(int,input(),split()))
1 22 33 444 555 666 777 888 999 00
Traceback (most recent call last):
  File "<pyshell#56>", line 1, in <module>
    marks = list(map(int,input(),split()))
NameError: name 'split' is not defined
>>> marks = list(map(int,input().split()))
... 1 22 33 444 555 666 777 888 999 00
SyntaxError: multiple statements found while compiling a single statement
>>> marks = list(map(int,input().split()))
... 1 2 3 4 5 6 6
SyntaxError: multiple statements found while compiling a single statement
>>> 
>>> KeyboardInterrupt
>>> KeyboardInterrupt
