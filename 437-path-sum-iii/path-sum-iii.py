# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def pathSum(self, root: TreeNode | None, targetSum: int) -> int:
        count = defaultdict(int)
        count[0] = 1

        def dfs(node, total):
            if not node:
                return 0


            total += node.val
            ans = count[total - targetSum]

            count[total] += 1

            ans += dfs(node.left, total)
            ans += dfs(node.right, total)

            count[total] -= 1

            return ans

        return dfs(root, 0)         
        