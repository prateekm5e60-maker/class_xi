l=[10,27,43,56,879.746434,95746]
element=int(input("enter your list ::"))
found=False
for i in range(0,len(l)):
     if l[i]==element:
          print(f"the position of {element} in list is {i+1}") 
          found=True
          break
if found==False:
    print(f"{element} not present in list")

          
        