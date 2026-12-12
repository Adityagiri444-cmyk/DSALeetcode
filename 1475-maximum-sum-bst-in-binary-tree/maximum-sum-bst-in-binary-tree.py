# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxSumBST(self, root: TreeNode | None) -> int:
        ans=0

        def dfs(node):
            nonlocal ans

            if not node:
                return float('inf'), float('-inf'),0

            lmin,lmax, ls = dfs(node.left)
            rmin, rmax, rs = dfs(node.right)

            if lmax < node.val < rmin:
                s = ls + rs + node.val
                ans = max(ans,s)

                return min(lmin, node.val), max(rmax, node.val), s

            return float('-inf'), float('inf'),0 

        dfs(root)
        return ans     