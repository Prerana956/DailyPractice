# Program 1: E-commerce Product Price Management System
# Question: Create a BST to store Product ID, Product Name and Price. Organize the BST based on product price.

# Operations:
# 1. Insert product.
# 2. Search product using price.
# 3. Display products in ascending order of price.
# 4. Find cheapest product.
# 5. Find most expensive product.
# 6. Delete product using Product ID.

class Node:
    def __init__(self,pid,pname,price):
        self.pid = pid
        self.pname = pname
        self.price = price
        self.right = None
        self.left = None

def insert(root,pid,pname,price):
    if root == None:
        return Node(pid,pname,price)
    elif price < root.price:
        root.left = insert(root.left,pid,pname,price)
    else:
        root.right = insert(root.right,pid,pname,price)
    return root

def search(root, price):
    if root == None:
        return

    if price < root.price:
        search(root.left, price)

    elif price > root.price:
        search(root.right, price)

    else:
        print(root.pid, root.pname, root.price)
        search(root.right, price)

def display(root):
    if root == None:
        return
    display(root.left)
    print(root.pid,root.pname,root.price)
    display(root.right)

def cheap(root):
    if root == None:
        return
    current = root
    while current.left!=None:
        current=current.left
    return current

def expensive(root):
    if root == None:
        return
    current = root
    while current.right!=None:
        current=current.right
    return current

def delete(root,pid):
    if root == None:
        return

    if root.pid == pid:

        if root.left == None and root.right == None:
            return None

        elif root.left == None:
            return root.right

        elif root.right == None:
            return root.left

        else:
            current = root.left

            while current.right != None:
                current = current.right

            root.pid=current.pid
            root.pname=current.pname
            root.price=current.price

            root.left = delete(root.left, current.pid)
    else:
        root.left = delete(root.left,pid)
        root.right = delete(root.right,pid)
    return root

root = None

while True:
    print("\n...product price management system.....")
    print("1. Insert product")
    print("2. Search product using price")
    print("3. Display products in ascending order of price")
    print("4. Find cheapest product")
    print("5. Find most expensive product")
    print("6. Delete product using Product ID")
    print("7.exit")

    ch = int(input("enter your choise:"))

    if ch == 1:
        pid = int(input("enter pid:"))
        pname = input("enter product name:")
        price = int(input("enter product price:"))
        root = insert(root,pid,pname,price)
        print("Product inserted successfully!")

    elif ch == 2:
        price = int(input("enter price to be search:"))
        search(root,price)


    elif ch == 3:
        
        display(root)

    elif ch == 4:
        p = cheap(root)
        if p != None:
            print("cheap product:",p.pid,p.pname,p.price)
        else:
            print("tree id empty!")

    elif ch == 5:
        p = expensive(root)
        if p != None:
            print("expensive prodcut:", p.pid,p.pname,p.price)
        else:
            print("tree is empty!")

    elif ch == 6:
        pid = int(input("enter pid to delete:"))
        root = delete(root,pid)

    elif ch == 7:
        print("program ended!")
        break

    else:
        print("invalid choice!")
  