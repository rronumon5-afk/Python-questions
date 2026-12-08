v=[2,3,7,8,9,10,15,23,45,60]
target=10
low=0
hi=len(v)-1
while low<=hi:
    mid=(low+hi)//2
    if v[mid]==target:
        print(v[mid])
        break
    elif v[mid]<target:
        low=mid+1 
    else:
        hi=mid - 1       
       