a=float(input("enter first number : "))
b=float(input("enter second number : "))
c=float(input("enter third number : "))
if(a>=b and a>=c):
    print(a,"is maximum number")
elif(b>=c and b>=a):
    print(b,"is maximum number")
else:
    print(c,"is maximum number")
if(a<=b and a<=c):
    print(a,"is minimum number")
elif(b<=c and b<=a):
    print(b,"is minimum number")
else:
    print(c,"is minimum number")