p=[1,1,2,2,3,3,4,4,5]
k=[]
for i in range(0,len(p)):
    if  p[i] not in k:
      k.append(p[i])
print(k)