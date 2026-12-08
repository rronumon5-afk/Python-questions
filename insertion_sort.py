v=[7,4,2,1,8,3,6,5]

for i in range(1,len(v)):
    j=i
    while j > 0 and v[j] < v[j-1]:
        v[j],v[j-1]=v[j-1],v[j]
        j=j-1
        
print(v)        