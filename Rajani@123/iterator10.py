# 10. Implement a generator that yields running maximum from a list Example: [3,1,4,2] → 3, 3, 4, 4


def maxNum(nums):
    maximum = nums[0]

    for num in nums:
        if num > maximum:
            maximum = num
        yield maximum


numbers = [3, 1, 4, 2]

for value in maxNum(numbers):
    print(value)

