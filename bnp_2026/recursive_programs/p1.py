l = [1,2,3,4,4,5,6]

def reverse_ls(lst, rev_ls=[]):
    if not lst:
        return rev_ls
    
    a = lst.pop()
    rev_ls.append(a)

    return reverse_ls(lst, rev_ls)


print("reverse list =",reverse_ls(l))
