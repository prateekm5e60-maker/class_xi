l=[10,20,30,40,50]
sum=00
for i in l:
    sum+=i
print(sum)
p=len(l)
average=sum/p
print(average)
highest=l[0]
for  i in range(0,len(l)):
    if l[i]>highest:
        highest=l[i]
print(highest)
LOWEST=l[0]
for  i in range(0,len(l)):
    if l[i]<LOWEST:
        LOWEST=l[i]
print(LOWEST)



