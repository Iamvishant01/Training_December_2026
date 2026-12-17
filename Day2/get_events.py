def get_evens(nums):
    return list(filter(lambda num: num % 2 == 0, nums))


numbers = [1, 2, 3, 4, 5, 6]
print(get_evens(numbers))