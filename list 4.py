t=[10,7,2,8,1]
key=9
for i in range(0,len(t)):
    e=key-t[i]
    if e in t:
        print(i,t.index(e))
        break
