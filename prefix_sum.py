#Question: Calculate the prefix sum of an array.
#inp: [8, 20, 12, 40]
#out: [8, 28, 40, 80]

a=[8,20,12,40]
b=[]
total=0
for i in a:
    total+=i
    b.append(total)
    
print(b)    
    
    