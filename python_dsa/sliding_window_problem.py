arr = [2,3,1,2,4,3]
target = 7

def find_sub_array(arr, target):
    sub_arr = []
    while arr:
        if sum(sub_arr) > target:
            sub_arr.pop(0)
        if sum(sub_arr) == target and not arr:
            sub_arr.append(arr.pop(0))
        else:
            sub_arr.append(arr.pop(0))

print(find_sub_array(arr, target))