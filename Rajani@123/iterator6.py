 #6.Create a generator that yields cumulative sum of numbers in a list. Example: [1,2,3] → 1, 3, 6

def sixth(nums):
    s = 0
    for i in nums:
        s += i
        yield s
nums = [1,2,3,4]
for i in sixth(nums):
    print(i)