a=[22,87,65,78,43,87,32,123,123,122]

largest=second_largest=float('-inf')
for num in a:
    if num>largest:
        second_largest=largest
        largest=num
    elif num>second_largest and num != largest:
        second_largest=num
if second_largest==float('-inf'):
    print("Second largest number does not exists.")
else:
    print(f'Second largest number is {second_largest}.')


# if(a[0]>a[1]):
#     max1=a[0]
#     max2=a[1]

# else:
#     max1=a[1]
#     max2=a[0]

# for i in range(2,len(a)):
#     if(a[i] > max1):
#         max2=max1
#         max1=a[i]
#     elif a[i]>max2 and a[i] != max1:
#         max2=a[i]

# print(max2)