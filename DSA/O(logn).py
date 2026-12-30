def find_name(names,target):
    names=[name.title() for name in names]
    names.sort()
    print(names)
    left=0
    right=len(names)-1

    while left <= right:
        middle=(left + right) // 2

        if names[middle] == target:
            return middle

        elif names[middle] < target:
            left = middle + 1

        else:
            right = middle -1
    return -1

names=["aniket","Bob","Charlie","Denim","Priya","Priyanka","Saloni","Erick"]
target="Priya"

print(find_name(names,target))