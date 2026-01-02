n=int(input("enter range of number : "))
coeven=0
coodd=0
for i in range(1,n+1):
    if(i%2==0):
        coeven+=1
    else:
        coodd+=1
print("Number of even numbers in range : ",coeven)
print("Number of odd numbers in range : ",coodd)