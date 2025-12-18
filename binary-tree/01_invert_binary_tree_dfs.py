class TreeNode:
    def __init__(self, value: int):
        self.value: int = value
        self.left: "TreeNode | None" = None
        self.right: "TreeNode | None" = None

    def __str__(self):
        left_str = str(self.left) if self.left else "None"
        right_str = str(self.right) if self.right else "None"
        return f"TreeNode({self.value}, left={left_str}, right={right_str})"


# DFS approach using recursion, the call stack is managed by the system itself
# We can use a iterative approach with BFS as well, but we'll need to manage the call stack with queues


def invert_binary_tree(node: TreeNode):
    if node is None:  # It means we're reached the leaf
        return None

    node.left, node.right = node.right, node.left
    invert_binary_tree(node.left)
    invert_binary_tree(node.right)

    return node


#       4
#     /   \
#    2     7
#   / \   / \
#  1   3 6   9
root = TreeNode(4)
root.left = TreeNode(2)
root.right = TreeNode(7)
root.left.left = TreeNode(1)
root.left.right = TreeNode(3)
root.right.left = TreeNode(6)
root.right.right = TreeNode(9)

print(invert_binary_tree(root))
