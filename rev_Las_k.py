
#Second Question: Reverse the last k elements of an array
#inp: lis = [1, 2, 3, 4, 5, 6], k = 3
#out: [1, 2, 3, 6, 5, 4]

lis=[1,2,3,4,5,6]
k=3
b=lis[:len(lis)-k]
c=lis[-k:][::-1]
new=b+c
print(new)



