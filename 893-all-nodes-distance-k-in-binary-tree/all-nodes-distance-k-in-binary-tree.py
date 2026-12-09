# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def distanceK(self, root: TreeNode, target: TreeNode, k: int) -> List[int]:
         parent = {}

         def dfs(node, par):
             if not node:
                return
             parent[node] = par
             dfs(node.left, node)
             dfs(node.right, node)

         dfs(root, None)

         q = deque([target])
         seen = {target}

         while q and k:
            for _ in range(len(q)):
                node = q.popleft()

                for n in [node.left, node.right, parent[node]]:
                    if n and n not in seen:
                        seen.add(n)
                        q.append(n)

            k -= 1

         return [n.val for n in q]
        