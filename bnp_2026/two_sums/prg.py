nums = [12,2,3,-4,5,6]
target = 11

def two_sum(nums, target):
    d = {}
    for no, num in enumerate(nums):
        if (target - num) in d:
            return [d[target - num], no]
        else:
            d[num] = no

    return []


print(two_sum(nums, target))