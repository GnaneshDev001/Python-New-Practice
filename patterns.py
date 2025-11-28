# n=int(input("enten a number:"))
# for i in range(n):
#     for j in range(1,n):
#         print(j,end=" ")

# n=int(input("enter n:"))
# skip=int(input('enter skip:'))
# a=1
# for i in range(n,0,-1):
#     if skip !=a:
#         for j in range(1,i+1):
#             print(a,end=" ")
#         print()
#     a+=1
       
   
# n=int(input("enter n:"))
# skip=int(input('enter skip:'))
# a=1
# for i in range(n,0,-1):
#     if skip !=a:
#         for j in range(1,i+1):
#             print(a,end=" ")
#         print()
#     a+=1

# n=int(input("enter n:"))     
#                                 * * * 
#                                 * * *
#                                 * * *
# for i in range(1,n):
#     for j in range(1,n):
#         print(i,end=" ")
#     print()

# n=int(input("enter n:"))  #*
# for i in range(1,n):      #* *
#     for j in range(i):    #* * *
#         print("*",end=" ")#* * * *
#     print()

# n=int(input("enter n:"))   #* * * *
# for i in range(n,0,-1):    #* * *
#     for j in range(i):     #* *
#         print("*",end=" ") #*
#     print()

n=int(input("enter n:")) #    *
for i in range(1,n):     #   * *
    for k in range(n-i): #  * * *
        print(" ",end="")# * * * *
    for j in range(i):
        print(" *",end="")
    print()
for i in range(n,0,-1):
    for k in range(n-i):
        print(" ",end="")
    for j in range(i):
        print(" *",end="")
    print()

