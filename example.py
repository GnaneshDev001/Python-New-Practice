a=5
b=2
c=4
if a>b:
    print("a is bigger")
else:
    print("b is bigger")

if a>b or a>c:
    print("a is bigger")
elif b>c:
    print("b is bigger")
else:
    print("c is bigger")

if a>b and a>c:
    print("a is bigger")
elif b>c and b>a:
    print("b is bigger")
else:
    print("c is bigger")
#using if-else:
a=10
b=1
c=6
if(a>b):
    if(a>c):
        print(" a is greater",a)
    else:
        print("c is gretert", c)
else:
    if(b>a):
        print("b is greter",b)
    else:
        print("c is greater",c)