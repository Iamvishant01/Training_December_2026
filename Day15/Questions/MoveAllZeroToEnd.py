arr = [0, 1, 9, 8, 4, 0, 0, 2, 7, 0, 6, 0, 9]
count = arr.count(0)
for _ in range(count):
    arr.remove(0)
arr.extend([0] * count)
print(arr)