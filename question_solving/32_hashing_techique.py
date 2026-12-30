#What is hasing is technique is used by set and dictionary(key) to create hasing table.Hashing table are best for seraching the element.With the help of hashing technique set and dictionary are stored element in hashing table.
# Example if we have aniket@gmail.com in this there is 14 words so 14 % 10 = 4 so this we store in 4 box.

def remove_duplicate(emails):
    seen=set() #Using set because of code optimization if we don't use set the time complexity will o(n) when we use the time complexity becomes 0(1) because set use hasing table to search the element.
    unique=[]
    for email in emails:
        if email not in seen:
            seen.add(email)
            unique.append(email)
    return unique

email=[
    "aniket@gmail.com",
    "ravi@gmail.com",
    "aniket@gmail.com",
    "chirag@gmail.com",
    "aniket@gmail.com",
    "adarsh@gmail.com",
    "aniket@gmail.com",
]

result=remove_duplicate(email)
print(result)