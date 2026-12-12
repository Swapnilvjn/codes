root = [1,2,3,4,5,None,8,None,None,6,7,9]
# Output: [4,2,6,5,7,1,3,9,8]
# 


def prepareBinaryTree(root, output=[], left=None, right=None, binary_tree=None):

    # if not root or len(root) == 0:
    #     return output
    # else:    
    #     no_of_nodes = len(root)
    #     head = None
    #     left = None
    #     right = None

    #     if no_of_nodes >= 3:

    #         head = root.pop(0)
    #         output = [head] + output
    #         left = root.pop(0)
    #         right = root.pop(0)
    #         if left is not None:
    #             output = [left] + output
    #         if right is not None:
    #             output = [right] + output

    #     return prepareBinaryTree(root, output, left, right)
    left = []
    right = []
    head = root.pop(0) if root else None
    while root:
        left_child = root.pop(0) if root else None
        left.append(left_child) if left_child is not None else None
        right_child = root.pop(0) if root else None
        right.append(right_child) if right_child is not None else None

    print(left)
    print(right)

    while left or right:
        left_child = left.pop(0) if left else None
        right_child = right.pop(0) if right else None
        if left_child is not None:
            output.append(left_child)
        if right_child is not None:
            output.append(right_child)
    print(output)
    
print(prepareBinaryTree(root))
