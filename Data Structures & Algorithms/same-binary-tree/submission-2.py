# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:

        def dfs(root1, root2):
            if not root1 and not root2:
                return [True, 0, 0]

            if not root1 or not root2:
                return [False, 0, 0]

            lefts = dfs(root1.left, root2.left)
            rights = dfs(root1.right, root2.right)

            if lefts[1] != lefts[2] or rights[1] != rights[2] or lefts[0] is False or rights[0] is False:
                return [False, 0, 0]

            return [True, root1.val, root2.val]
        
        if not p and not q:
            return True
        
        return dfs(p, q)[0] and p.val == q.val