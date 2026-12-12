class LN:

    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

head = LN(1, LN(2, LN(3, LN(4, LN(5)))))

def reverse_list(head, ls_prev=None):
    
    if head is None:
        return head

    n = head.next
    p = LN(head.val, ls_prev)
    
    if n is None:
        return p
    else:
        return reverse_list(n, p)

def print_list(head):
    values = []
    current = head
    while current:
        values.append(current.val)
        current = current.next
    print(values)

print_list(reverse_list(head))