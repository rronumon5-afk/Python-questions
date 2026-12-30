# #You are given a list of numbers and a target value. Write a Python program to find all pairs of numbers whose sum equals the target value.
# #numbers = [2, 4, 3, 5, 7, 1, 6]
# target = 8


# Expected Output:
# (2, 6)
# (7, 1)
# (3, 5)
nums=[2,4,3,5,7,1,6]
target=8

for i in range (len(nums)):
    for  j in range (i+1,len(nums)):
        if nums[i]+nums[j]==target:
            print(nums[i],nums[j])
