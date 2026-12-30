def clean(names):
    names.sort()
    left=0
    for right in range(1,len(names)):
        if names[right] != names[left]:
            left = left + 1
            names[left] = names[right]
    return left + 1

names=["Aniket","Sameer","Adarsh","Vivek","Aniket","Sameer","Varun"]
count=clean(names)
print(names[:count])
        