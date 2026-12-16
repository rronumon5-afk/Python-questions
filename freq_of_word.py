##Question: Find the Most Frequently Occurring Word

#Write a Python program that takes a sentence as input and finds the word that appears the most number of times.
a = "python is easy and python is powerful and Python is popular".lower().split()
freq={}
frequency=0
for i in a:
    if i in freq:
        freq[i]+=1
    else:
        freq[i]=1
    print(freq)  
    
    if freq[i]>frequency:
        frequency=freq[i]
        word=i
print("frequency:",frequency)
print("word: ",word)              
                     
        
        
    