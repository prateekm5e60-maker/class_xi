l=[1,2,0,4,0,0]
p=[]
for i in l:
    if i==0:
        l.pop(l.index(i))
        p.append(0)
        
print(l+p)