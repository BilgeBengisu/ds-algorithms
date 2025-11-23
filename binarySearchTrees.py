class Node:
    def __init__(self, key):
        self.left = None
        self.right = None
        self.val = key

def insert(root, key):
    if root is None:
        return Node(key)
    else:
        if root.val < key:
            root.right = insert(root.right, key)
        else:
            root.left = insert(root.left, key)
    return root

def inorder(root):
    if root:
        inorder(root.left)
        print(root.val, end=' ')
        inorder(root.right)
 

r = Node(50)
r = insert(r, 30)
r = insert(r, 20)
r = insert(r, 40)
r = insert(r, 70)
r = insert(r, 60)
r = insert(r, 80)
print("Inorder traversal of the given tree:")
inorder(r)

def binary_search(root, key):
    if root is None or root.val == key:
        return root
    if root.val < key:
        return binary_search(root.right, key)
    return binary_search(root.left, key)

binary_search_result = binary_search(r, 60)
if binary_search_result:
    print(f"\nElement {binary_search_result.val} found in the tree.")