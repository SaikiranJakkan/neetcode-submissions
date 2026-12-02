# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        nums = []

        def inorder_dfs(root):
            if not root:
                return

            inorder_dfs(root.left)
            nums.append(root.val)
            inorder_dfs(root.right)

        inorder_dfs(root)

        return nums[k-1]

