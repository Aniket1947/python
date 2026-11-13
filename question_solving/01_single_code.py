num=int(input("Enter the Number:"))


if num < 5 or num  >10:
    raise ValueError ("Value should be between 5 and 10.")     
else:
    print(num)