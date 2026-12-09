#Question 2: Find the first non-repeating character in a string.
a="mmaallus"
d={}
for i in a:
    if i in d:
        d[i]+=1
    else:
        d[i]=1
    print(d)
    
for i in a:
    if d[i]==1:
        print(i)
        break            
