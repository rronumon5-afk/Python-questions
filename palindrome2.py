a=input("enter a string:").lower()
r=""
for i in a:
    r=i+r
print(r)
if r==a:
    print("palindrome")
else:
    print("not palindrome")        