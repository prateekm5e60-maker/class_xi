p=[2,3,4,5,6,7,8,9]
k=[]
m=[]
for i in range(0,len(p)):
    if p[i]%2==0:
        k.append(p[i])
    else:
        m.append(p[i])

print(k)
print(m)