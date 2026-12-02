#Today's question: Check if two strings are anagrams.

#Inp : s1 = "Silent", s2 = "Listen"
#Inp : s1 = "Hey", s2 = "Hi"
#Out: False

s1=list(input("Enter the first word:").lower())
s2=list(input("Enter the second word:").lower())

for i in range(len(s1)):
    for j in range(i+1,len(s1)):
        if ord(s1[i])>ord(s1[j]):
            s1[i],s1[j]=s1[j],s1[i]
            
for i in range(len(s2)):
    for j in range(i+1,len(s2)):
        if ord(s2[i])>ord(s2[j]):
            s2[i],s2[j]=s2[j],s2[i]            
print(s1==s2)            
            
            
            
        


                
         