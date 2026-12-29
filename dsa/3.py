class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


def insert(root, data):

    if root is None:
        return Node(data)

    if data < root.data:
        root.left = insert(root.left, data)

    else:
        root.right = insert(root.right, data)

    return root


def search(root, key):

    if root is None:
        return False

    if root.data == key:
        return True

    if key < root.data:
        return search(root.left, key)

    else:
        return search(root.right, key)


def inorder(root):

    if root:
        inorder(root.left)
        print(root.data, end=" ")
        inorder(root.right)


def minimum(root):

    while root.left:
        root = root.left

    return root.data


def maximum(root):

    while root.right:
        root = root.right

    return root.data


root = None

while True:
    print("\n1.Insert 2.Search 3.Inorder 4.Minimum 5.Maximum 6.Exit")

    ch = int(input("Enter choice: "))

    if ch == 1:
        data = int(input("Enter data: "))
        root = insert(root, data)

    elif ch == 2:
        key = int(input("Enter search element: "))

        if search(root, key):
            print("Element found")
        else:
            print("Element not found")

    elif ch == 3:
        inorder(root)
        print()

    elif ch == 4:
        if root:
            print("Minimum:", minimum(root))
        else:
            print("Tree is empty")

    elif ch == 5:
        if root:
            print("Maximum:", maximum(root))
        else:
            print("Tree is empty")

    elif ch == 6:
        break