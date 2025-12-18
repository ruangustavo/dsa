from collections import deque


class TreeNode:
    def __init__(self, value: int):
        self.value: int = value
        self.left: "TreeNode | None" = None
        self.right: "TreeNode | None" = None

    def __str__(self):
        left_str = str(self.left) if self.left else "None"
        right_str = str(self.right) if self.right else "None"
        return f"TreeNode({self.value}, left={left_str}, right={right_str})"


def invert_binary_tree(node: TreeNode):
    queue = deque[TreeNode](
        [node]
    )  # We're using "deque" because it's a doubly-linked list that makes popleft O(1)

    while queue:
        current = queue.popleft()

        current.left, current.right = current.right, current.left

        if current.left:
            queue.append(current.left)
        if current.right:
            queue.append(current.right)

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
