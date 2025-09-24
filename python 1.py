num=int(input())
c=0
for i in range(1,num):
    if(num%i==0):
        c+=i
if(num==c):
    print("Perfect number")
else:
    print("Not a perfect number")
