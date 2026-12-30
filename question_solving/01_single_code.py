from functools import reduce
# def sum(numbers):
#     total=0
#     for num in numbers:
#         total +=num
#     return total

# l=[1,2,3,4,5,6,7,8,9]
# new_list=list(map(lambda x:x**2 ,l))
# print(new_list)


# new_list=list(filter(lambda x:x%2==0,l))
# print(new_list)


# new_list=reduce(lambda x,y:x+y,l)
# print(new_list)

# print(sum(l))


l=[1,2,3,4,5,6,7]
list1=list(map(lambda x : x**2,l))
print(list1)