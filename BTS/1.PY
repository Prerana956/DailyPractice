def delete(root, key):

    if root is None:
        return None

    if key < root.data:
        root.left = delete(root.left, key)

    elif key > root.data:
        root.right = delete(root.right, key)

    else:

        # Case 1: No child
        if root.left is None and root.right is None:
            return None

        # Case 2: One child
        elif root.left is None:
            return root.right

        elif root.right is None:
            return root.left

        # Case 3: Two children
        else:
            temp = root.right

            while temp.left is not None:
                temp = temp.left

            root.data = temp.data

            root.right = delete(root.right, temp.data)

    return root

