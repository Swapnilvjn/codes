arr = [2, 7, 11, 15]
target = 9

def two_sums(arr, target):
    seen = {}
    for n,i in enumerate(arr):
        c = target - i
        if c in seen:
            return (seen.get(c), n)
        else:
            seen[i] = n

indices = two_sums(arr, target)
print("indices=", indices)