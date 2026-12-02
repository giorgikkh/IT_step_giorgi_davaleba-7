lst = ['a', 'b', 2, 4, 2, 'c', 'j', 1, 'b', 'd', 'c', 4, 1]

unique = [x for x in lst if lst.count(x) == 1]

for item in lst:
    if item not in unique:
        unique.append(item)

print(unique)
