"""
Interactive AVL Tree Visualization
==================================

Features:
- Step-by-step insertion
- Self-balancing (AVL rotations)
- Tree visualization after operations
- Inserting another tree into the existing one
- Deleting a subtree by its root value
"""

# ============================================================
# NODE
# ============================================================

class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None
        self.height = 1


# ============================================================
# AVL TREE WITH STEPS
# ============================================================

class AVLTree:

    def height(self, node):
        return node.height if node else 0

    def update_height(self, node):
        node.height = 1 + max(
            self.height(node.left),
            self.height(node.right)
        )

    def balance(self, node):
        return self.height(node.left) - self.height(node.right) if node else 0

    # ============================================================
    # VISUALIZATION
    # ============================================================

    def print_tree(self, node, level=0, prefix="Root: "):
        if node:
            print(" " * (level * 4) + prefix + str(node.value))
            if node.left or node.right:
                self.print_tree(node.left, level + 1, "L--- ")
                self.print_tree(node.right, level + 1, "R--- ")

    # ============================================================
    # ROTATIONS
    # ============================================================

    def rotate_right(self, y):
        print("\n🔄 RIGHT ROTATION at", y.value)

        x = y.left
        T2 = x.right

        x.right = y
        y.left = T2

        self.update_height(y)
        self.update_height(x)

        return x

    def rotate_left(self, x):
        print("\n🔄 LEFT ROTATION at", x.value)

        y = x.right
        T2 = y.left

        y.left = x
        x.right = T2

        self.update_height(x)
        self.update_height(y)

        return y

    # ============================================================
    # INSERT WITH STEPS
    # ============================================================

    def insert(self, node, value):
        print(f"\n➡️ Insert: {value}")

        if not node:
            print(f"   ✔ Create node {value}")
            return Node(value)

        if value < node.value:
            print(f"   go LEFT from {node.value}")
            node.left = self.insert(node.left, value)
        else:
            print(f"   go RIGHT from {node.value}")
            node.right = self.insert(node.right, value)

        self.update_height(node)
        balance = self.balance(node)
        print(f"   Node {node.value}, balance = {balance}")

        # LL
        if balance > 1 and value < node.left.value:
            print("⚠️ LL case")
            return self.rotate_right(node)

        # RR
        if balance < -1 and value > node.right.value:
            print("⚠️ RR case")
            return self.rotate_left(node)

        # LR
        if balance > 1 and value > node.left.value:
            print("⚠️ LR case")
            node.left = self.rotate_left(node.left)
            return self.rotate_right(node)

        # RL
        if balance < -1 and value < node.right.value:
            print("⚠️ RL case")
            node.right = self.rotate_right(node.right)
            return self.rotate_left(node)

        return node

    # ============================================================
    # TREE MERGE & SUBTREE DELETION
    # ============================================================

    def insert_tree(self, target_root, source_root):
        """Inserts all nodes from source_root tree into target_root tree."""
        if not source_root:
            return target_root

        target_root = self.insert(target_root, source_root.value)
        target_root = self.insert_tree(target_root, source_root.left)
        target_root = self.insert_tree(target_root, source_root.right)
        return target_root

    def _rebalance(self, node):
        """Restores node balance after subtree deletion."""
        self.update_height(node)
        balance = self.balance(node)

        # LL
        if balance > 1 and self.balance(node.left) >= 0:
            return self.rotate_right(node)
        # LR
        if balance > 1 and self.balance(node.left) < 0:
            node.left = self.rotate_left(node.left)
            return self.rotate_right(node)
        # RR
        if balance < -1 and self.balance(node.right) <= 0:
            return self.rotate_left(node)
        # RL
        if balance < -1 and self.balance(node.right) > 0:
            node.right = self.rotate_right(node.right)
            return self.rotate_left(node)

        return node

    def delete_subtree(self, node, value):
        """Deletes the node with the given value along with all its descendants."""
        if not node:
            return None

        if value == node.value:
            print(f"\n🗑️ Deleted subtree with root {value}")
            return None

        if value < node.value:
            node.left = self.delete_subtree(node.left, value)
        else:
            node.right = self.delete_subtree(node.right, value)

        return self._rebalance(node)


# ============================================================
# DEMO RUN
# ============================================================

tree = AVLTree()
root = None

# 1. Create the main tree
values = [10, 20, 30, 40, 50, 25]
for v in values:
    root = tree.insert(root, v)

print("\n🌳 MAIN TREE:")
tree.print_tree(root)
print("\n" + "=" * 40)

# 2. Create the second tree to insert
sub_root = None
for v in values:
    sub_root = tree.insert(sub_root, v)

print("\n🌱 SECOND TREE (to be inserted):")
tree.print_tree(sub_root)

# 3. Insert the second tree into the main tree
root = tree.insert_tree(root, sub_root)
print("\n🌳 MAIN TREE AFTER INSERTING SECOND TREE:")
tree.print_tree(root)
print("\n" + "=" * 40)

# 4. Delete the subtree with root 40 (along with its descendants 35 and 50)
root = tree.delete_subtree(root, 40)
print("\n🌳 MAIN TREE AFTER DELETING SUBTREE 40:")
tree.print_tree(root)
