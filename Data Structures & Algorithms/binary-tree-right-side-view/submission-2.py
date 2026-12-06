# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        ans = []
        q = deque()
        q.append(root)

        while q:
            lev = None
            for i in range(len(q)):
                node = q.popleft()
                if node:
                    lev = node.val
                    q.append(node.left)
                    q.append(node.right)
            if lev is not None:
                ans.append(lev)
        return ans