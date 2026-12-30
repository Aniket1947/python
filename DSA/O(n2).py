def find_duplicate(number):
    for i in range(len(number)):
        for j in range(len(number)):
            if i != j and number[i] == number[j]:
                return True
    return False


numbers=[10,20,30,40,50,60]

result=find_duplicate(numbers)

if result:
    print("Duplicate Found.")
else:
    print("Duplicate Not Found.")