n=int(input("Enter the number here:")) #Takes an input for word you are going to enter

groups={} # Creating a empty dictionary to stored the key value pairs for grouping

for i in range(n): #For loop will run n number of time.
    word=input().strip() # word variable take a input from user and strip the leading and trailing spaces.
    key="".join(sorted(word)) #This line first sorted the word into list and then again get converted into string with the join 

    if key not in groups: #This if statement key weather the key is present or not in groups dictionary if not then it create a empty list with key 
        groups[key]=[] # Like this example: 'aet':[]

    groups[key].append(word) #The word key store inside the dictionary with there key.words are store at the end. 

for group in groups.values(): #This is use to get only the values of the dictionary.This will provides value into list.
    print(f'Group Words:{" ".join(group)}') #This convert your list into string
    