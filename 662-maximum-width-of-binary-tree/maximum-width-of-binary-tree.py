# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def widthOfBinaryTree(self, root: TreeNode | None) -> int:
         q = deque([(root, 0)])
         ans = 0

         while q:
            size = len(q)
            base = q[0][1]
            first = last = 0

            for i in range(size):
                node, idx = q.popleft()
                idx -= base

                if i == 0:
                    first = idx
                if i == size - 1:
                    last = idx

                if node.left:
                    q.append((node.left, 2 * idx))
                if node.right:
                    q.append((node.right, 2 * idx + 1))

            ans = max(ans, last - first + 1)

         return ans
        