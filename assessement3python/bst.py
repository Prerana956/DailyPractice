class Node:
    def __init__(self,data):
        self.data = data
        self.left = None
        self.right = None

#inserting node
def insert(root,data):
        if root == None:
            return Node(data)
        elif data < root.data:
            root.left = insert(root.left,data)
        else:
            root.right = insert(root.right,data)
        
        return root
#searching
def search(root,key):
        if root == None:
            return False
        elif root.data == key:
            return True
        elif key < root.data:
            return search(root.left,key)
        else:
            return search(root.right,key)
#tree traverse
#inorder
def inorder(root):
    if root == None:
        return
    inorder(root.left)
    print(root.data,end=" ")
    inorder(root.right)
#preorder
def preorder(root):
    if root == None:
        return
    print(root.data,end=" ")
    preorder(root.left)
    preorder(root.right)
#postorder
def postorder(root):
    if root == None:
        return
    postorder(root.left)
    postorder(root.right)
    print(root.data,end=" ")

#delation in bst
def delete(root,key):

    if root == None:
        return None
    
    if key < root.data:
        root.left = delete(root.left,key)

    elif key > root.data:
        root.right = delete(root.right,key)

    else:
        if root.left == None and root.right == None:
            return None
        
        elif root.left == None:
            return root.right
        
        elif root.right == None:
            return root.left
        
        else:
            current = root.left
            while current.right!=None:
                current=current.right
            root.data = current.data
            root.left = delete(root.left,current.data)
            
        return root

#minimum value in bst
def min(root):
    if root==None:
        return None
    current = root
    while current.left != None:
        current=current.left
    return current.data


#maximum value in bst
def max(root):
    if root == None:
        return None
    current = root
    while current.right!=None:
        current=current.right
    return current.data

#height of bst
def height(root):
    if root == None:
        return -1
    left_height = height(root.left)
    right_height = height(root.right)
    return 1 + max(left_height,right_height)

#count total nodes in whole tree
def count(root):
    if root == None:
        return 0
    left_count = count(root.left)
    right_count = count(root.right)
    return 1 + left_count + right_count 

