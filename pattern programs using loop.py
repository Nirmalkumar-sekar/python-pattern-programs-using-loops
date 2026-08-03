Python 3.13.0 (tags/v3.13.0:60403a5, Oct  7 2024, 09:38:07) [MSC v.1941 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
# pattern programs using for loop
# right triangle

for i in range (1,6):
    for j in range(0,i):
        print(i,end=' ')

        
1 2 2 3 3 3 4 4 4 4 5 5 5 5 5 
for i in range (1,6):
    for j in range(0,i):
        print(i,end=' ')
    print()

    
1 
2 2 
3 3 3 
4 4 4 4 
5 5 5 5 5 
# here i ----> outer loop----> tells which number to print
# here j -----> inner loop ----> tells how many times to print
for i in range (1,6):
    for j in range(0,i):
        print('*',end=' ')
    print()

    
* 
* * 
* * * 
* * * * 
* * * * * 
for i in range (1,6):
    for j in range(0,i):
        print(j,end=' ')
    print()

    
0 
0 1 
0 1 2 
0 1 2 3 
0 1 2 3 4 
for i in range (1,6):
    for j in range(0,i):
        print(i+64,end=' ')
    print()

    
65 
66 66 
67 67 67 
68 68 68 68 
69 69 69 69 69 
for i in range (1,6):
    for j in range(0,i):
        print((chr=i+64),end=' ')
    print()
    
SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?

for i in range(1, 6):
    for j in range(0, i):
        print(chr(i + 64), end=' ')
    print()

    
A 
B B 
C C C 
D D D D 
E E E E E 
for i in range(1, 6):
    for j in range(0, i):
        print(i + 96, end=' ')
    print()

    
97 
98 98 
99 99 99 
100 100 100 100 
101 101 101 101 101 
for i in range(1, 6):
    for j in range(0, i):
        print(chr(i + 96), end=' ')
    print()

    
a 
b b 
c c c 
d d d d 
e e e e e 

#Inverse
for i in range(5,0,-1):
    for j in range(0, i):
        print(i, end=' ')
    print()

    
5 5 5 5 5 
4 4 4 4 
3 3 3 
2 2 
1 
for i in range(5,0,-1):
    for j in range(0, i):
        print('*', end=' ')
    print()

    
* * * * * 
* * * * 
* * * 
* * 
* 
for i in range(5,0,-1):
    for j in range(0, i):
        print(i+96, end=' ')
    print()

    
101 101 101 101 101 
100 100 100 100 
99 99 99 
98 98 
97 
for i in range(5,0,-1):
    for j in range(0, i):
        print(chr(i+96), end=' ')
    print()

    
e e e e e 
d d d d 
c c c 
b b 
a 
>>> for i in range(5,0,-1):
...     for j in range(0, i):
...         print(i+64, end=' ')
...     print()
... 
...     
69 69 69 69 69 
68 68 68 68 
67 67 67 
66 66 
65 
>>> for i in range(5,0,-1):
...     for j in range(0, i):
...         print(chr(i+64), end=' ')
...     print()
... 
...     
E E E E E 
D D D D 
C C C 
B B 
A 
