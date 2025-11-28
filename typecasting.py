#int type:
n=1234
string=(str(n))
print(type(string))
print(float(n))
print(complex(n))
# print(tuple(n)) cannot convert int into tuple
# print(list(n))cannot convert int into list
# print(set(n)) cannot convert in into set
# print(dict(n)) cannot convert int into dict
# print(bytes(n))
# print(bytearray(n))
stri="gnana"
# print(int(stri)) cannot convert string into integer.
print(list(stri)) 
print(tuple(stri))
# print(dict(stri)) cannot convert string into dict
print(set(stri))
print(frozenset(stri))
# print(bytes(stri)) need an encoding
# print(bytearray(stri))need an encoding
#list
li=[1,2,3,4]
print(tuple(li))
print(set(li))
a=str(li)
print(a)
print(type(a))
# print(dict(li))
print(bytes(li))
print(bytearray(li))
#dict
num={"id":101,"name":"gnana"}
a=(str(num))
print(type(a))
print(a)
print(list(num))#gets only keys but not values
print(tuple(num))#gets only keys but not values
print(set(num))#gets only keys but not values
#tuple
numbers=(1,2,3,4,5)  
ab=(str(numbers))
print(type(ab))
print(list(numbers))
print(set(numbers))
print(bytearray(numbers))
print(bytes(numbers))
# print(int(numbers))