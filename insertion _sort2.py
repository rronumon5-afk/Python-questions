v=[7,4,2,1,8,3,6,5]
for i in range(1,len(v)):
    key=v[i]
    j=i-1
    while j>=0 and v[j]>key:
        v[j+1]=v[j]
        j-=1
        v[j+1]=key
print(v)        
        