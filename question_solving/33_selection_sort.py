# def bubble_sort(nums):
#     n=len(nums)
#     for i in range(n):
#         for j in range(0,n-i-1):
#             if nums[j] > nums[j+1]:
#                 nums[j],nums[j+1]=nums[j+1],nums[j]
#     return nums


# numbers=[100,80,30,40,60,20,70,90,10,50]
# print(bubble_sort(numbers))


##############################

def selection_sort(numbers):
    n = len(numbers)
    for i in range(n - 1):
        min_index = i
        for j in range(i + 1, n):
            if numbers[j] < numbers[min_index]:
                min_index = j
        if min_index != i:
            numbers[i], numbers[min_index] = numbers[min_index], numbers[i]
    return numbers


