class TreeNode:
    def __init__(self, value: int):
        self.value: int = value
        self.left: "TreeNode | None" = None
        self.right: "TreeNode | None" = None

    def __str__(self):
        left_str = str(self.left) if self.left else "None"
        right_str = str(self.right) if self.right else "None"
        return f"TreeNode({self.value}, left={left_str}, right={right_str})"


def maximum_depth_binary_tree(node: TreeNode):
    if node is None:
        return 0

    return 1 + max(
        maximum_depth_binary_tree(node.left), maximum_depth_binary_tree(node.right)
    )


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

print(maximum_depth_binary_tree(root))
