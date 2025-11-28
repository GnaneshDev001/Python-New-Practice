a=int(input("Give a:"))
b=int(input("Give b:"))
c=int(input("Give c:"))
#if
if [a>b]: #
    print("True")
#if-else
if a>10 and b<20:
    print('true')
else:
    print('false')
#if-elif-else
if a>b:
    print(a)
elif a<b:
    print(b)
elif b>a:
    print("chandu")
else:
    print('Gnana')
#nested-if
if a>b:
    print(a+b)
    if b<a:
        print(a+b+a)
else:
    print("nested if")
#match case:
num = int(input("Enter a number: "))

match num:
    case 1:
        print("One")
    case 2:
        print("Two")
    case 3:
        print("Three")
    case default:
        print("Invalid number")
#print bigger number among two numbers using OR logic
if a>b or a>c:
    print('a is bigger')
elif b>c :
    print("b is bigger")
else:
    print('c is bigger')
#print bigger number among two numbers using AND logic
if a>b and a>c:
    print("a is bigger")
elif b>a and b>c:
    print("b is bigger")
else:
    print("c is bigger")

#using ternary
print("a is bigger")if a>b else print("b is bigger")
#using return function
def even():
    return "even" if a%2==0 else print("odd")
print(even())
