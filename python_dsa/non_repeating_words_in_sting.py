s = "swiss"


def get_non_repeating_chars(s):
    non_repeating_char = None
    hash_map = {}
    if s:
        for i in s:
            if i in hash_map:
                hash_map[i] = hash_map[i] + 1
            else:
                hash_map[i] = 1

        for i in s:
            if hash_map.get(i) == 1:            
                non_repeating_char = i
                break
       
    return non_repeating_char
    
non_repeating_char = get_non_repeating_chars(s)
if non_repeating_char:
    print("non_repeaing_char=", non_repeating_char)
else:
    print("No non repeating char")