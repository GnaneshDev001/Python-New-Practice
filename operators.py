#arthimetic operator:
a=5
b=3
lis=[1,2,3]

print(a+b)#8
print(a-b)#2
print(a*b)#15
print(a/b)#1.000
print(a%b)#2
print(a**b)#125
print(a//b)#1

#logical operator
print(a&b)#1
print(a|b)#7
print(not a)#false
print(not b)#false

#comparison operator
print(a<b) #false
print(a>b)#true
print(a<=b)#false
print(a>=b)#true

#membership operator
print( 1 not in lis)#false
print( 1  in lis)#True
print(a is b) #false compares between  two  single element
print(a is not b)#true

#Assignment operator
a=b#5=3
print(a)#3
b+=1#increment operator
print(b)#4
a-=1#decrement operator
print(a)#2
a*=2#multiply
print(a)#4
a/=2 #divide
print(a)#2.0
b//=2
print(b)#2
a%=1
print(a)#0.0 
#bitwise operator
b&=2#bitwise and operator
print(b)
b|=2#bit wise OR operator
print(b)#2
# Bit 1	Bit 2	XOR
# 0	    0	     0
# 1	    1	     0
# 1	    0	     1
# 0	    1	     1
b^=2#xor operation
print(b)#0

#shift operator
#left shift by two bits
A=5
A=A<<2 #5*2*2(2 means multiplying with 2 of 2 times as mentioned)
print(A) 
# right Shift by two bits
A=A>>2 #20/2/2=5
print(A)
