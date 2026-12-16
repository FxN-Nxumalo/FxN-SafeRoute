# Question 4.1 - Create a Hash Table

class SuburbHashTable:
    def __init__(self):
        self.table = [[] for _ in range(11)]

    def hash_key(self, suburb):
        return sum(ord(c) for c in suburb) % 11

    def add(self, suburb):
        index = self.hash_key(suburb)
        if suburb not in self.table[index]:
            self.table[index].append(suburb)

    def find(self, suburb):
        index = self.hash_key(suburb)
        return suburb in self.table[index]


suburbs = SuburbHashTable()

print("SafeRoute Hash Table is ready!")
# Step 2 - Register eight SafeRoute suburbs

suburb_names = [
    "Wafflewood", "Bumblebrook", "Cleverton", "Sunnyridge",
    "Pepperhill", "Moonstone", "Whistlewood", "Brightside"
]

suburbs = SuburbHashTable()

for name in suburb_names:
    suburbs.add(name)
    print("Registered:", name)

print("\nTotal suburbs:", sum(len(bucket) for bucket in suburbs.table))
# Question 4.1 - Binary Search Tree

class Node:
    def __init__(self, name):
        self.name = name
        self.left = None
        self.right = None

# Add a suburb
def bst_add(root, name):
    if root is None:
        return Node(name)

    if name < root.name:
        root.left = bst_add(root.left, name)
    elif name > root.name:
        root.right = bst_add(root.right, name)

    return root

# Find a suburb
def bst_find(root, name):
    if root is None:
        return False

    if root.name == name:
        return True

    if name < root.name:
        return bst_find(root.left, name)

    return bst_find(root.right, name)

bst_root = None

print("SafeRoute Binary Search Tree is ready!")
# Step 5 - Add eight suburbs to the BST

for name in suburb_names:
    bst_root = bst_add(bst_root, name)
    print("Added:", name)

# Search for a suburb
print("\nSearch result:", bst_find(bst_root, "Wafflewood"))
# Question 4.2 - Alphabetical Hash Table listing

all_suburbs = []

for bucket in suburbs.table:
    all_suburbs.extend(bucket)

print("Hash Table Suburbs (Alphabetical Order):")

for name in sorted(all_suburbs):
    print(name)
